#!/usr/bin/env python3
"""Allowlisted GitHub <-> Colab analysis worker. Python 3.10+."""
from __future__ import annotations
import base64, hashlib, json, os, struct, sys, time, traceback
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

OWNER = "vuangiumt00"
REPO = "moba_map"
BRANCH = "main"
API = f"https://api.github.com/repos/{OWNER}/{REPO}/contents"
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
POLL_SECONDS = int(os.environ.get("POLL_SECONDS", "45"))
MAX_CYCLES = int(os.environ.get("MAX_CYCLES", "0"))  # 0 = run until interrupted
DEFAULT_SO = Path("/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so")

if not TOKEN:
    raise SystemExit("Missing GITHUB_TOKEN. Add it to Colab Secrets and restart this cell.")

def api(path: str, method: str = "GET", payload: dict | None = None):
    """GitHub Contents API with bounded retry for transient network/rate-limit errors."""
    data = json.dumps(payload).encode() if payload is not None else None
    url = f"{API}/{path}?ref={BRANCH}" if method == "GET" else f"{API}/{path}"
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
        "User-Agent": "moba-map-colab-worker"
    }
    for attempt in range(6):
        req = Request(url, data=data, method=method, headers=headers)
        try:
            with urlopen(req, timeout=45) as r:
                return json.loads(r.read().decode())
        except HTTPError as e:
            body = e.read().decode(errors="replace")
            if e.code in (429, 500, 502, 503, 504) and attempt < 5:
                retry_after = e.headers.get("Retry-After")
                delay = min(120, int(retry_after)) if retry_after and retry_after.isdigit() else min(60, 2 ** attempt)
                print(f"[worker] GitHub HTTP {e.code}; retry in {delay}s")
                time.sleep(delay)
                continue
            raise RuntimeError(f"GitHub API {e.code}: {body[:1000]}") from e
        except (TimeoutError, OSError) as e:
            if attempt >= 5:
                raise
            delay = min(60, 2 ** attempt)
            print(f"[worker] network error {type(e).__name__}; retry in {delay}s")
            time.sleep(delay)
    raise RuntimeError("GitHub API retry budget exhausted")

def get_text(path: str):
    obj = api(path)
    return base64.b64decode(obj["content"]).decode("utf-8"), obj["sha"]

def put_text(path: str, content: str, message: str, sha: str | None = None):
    # Idempotent writes recover when a result was committed before a runtime reset.
    if sha is None:
        try:
            sha = api(path).get("sha")
        except RuntimeError as e:
            if "GitHub API 404" not in str(e):
                raise
    payload = {"message": message, "content": base64.b64encode(content.encode()).decode(), "branch": BRANCH}
    if sha:
        payload["sha"] = sha
    return api(path, "PUT", payload)

def va_to_offset(data: bytes, va: int) -> int:
    """Map an ELF32 VA only through a validated, file-backed PT_LOAD segment."""
    if len(data) < 52 or data[:4] != b"\x7fELF":
        raise ValueError("Input is not a complete ELF header")
    if data[4] != 1 or data[5] != 1:
        raise ValueError("Expected ELF32 little-endian")
    e_phoff = struct.unpack_from("<I", data, 28)[0]
    e_phentsize, e_phnum = struct.unpack_from("<HH", data, 42)
    if e_phnum and e_phentsize < 32:
        raise ValueError("Invalid ELF program-header entry size")
    table_end = e_phoff + e_phentsize * e_phnum
    if e_phoff > len(data) or table_end > len(data):
        raise ValueError("ELF program-header table is out of bounds")
    for i in range(e_phnum):
        off = e_phoff + i * e_phentsize
        p_type, p_offset, p_vaddr, _, p_filesz, _, _, _ = struct.unpack_from("<IIIIIIII", data, off)
        if p_type != 1 or p_filesz == 0:
            continue
        if p_offset > len(data) or p_filesz > len(data) - p_offset:
            raise ValueError(f"PT_LOAD[{i}] file range is out of bounds")
        if p_vaddr <= va < p_vaddr + p_filesz:
            return p_offset + va - p_vaddr
    raise ValueError(f"VA 0x{va:X} is not inside a file-backed PT_LOAD")


def parse_elf32(data: bytes) -> dict:
    """Parse bounded ELF32 little-endian headers, PT_LOADs, sections and symbols."""
    if len(data) < 52 or data[:4] != b"\x7fELF":
        raise ValueError("Input is not a complete ELF header")
    if data[4] != 1 or data[5] != 1:
        raise ValueError("Expected ELF32 little-endian")
    e_type, e_machine = struct.unpack_from("<HH", data, 16)
    e_entry, e_phoff, e_shoff, e_flags = struct.unpack_from("<IIII", data, 24)
    e_ehsize, e_phentsize, e_phnum, e_shentsize, e_shnum, e_shstrndx = struct.unpack_from("<HHHHHH", data, 40)
    if e_ehsize < 52:
        raise ValueError("Invalid ELF header size")
    if e_phnum and e_phentsize < 32:
        raise ValueError("Invalid ELF program-header entry size")
    if e_shnum and e_shentsize < 40:
        raise ValueError("Invalid ELF section-header entry size")

    def checked_table(offset: int, count: int, stride: int, minimum: int, label: str):
        if count == 0:
            return
        if stride < minimum or offset > len(data) or count > (len(data) - offset) // stride:
            raise ValueError(f"ELF {label} table is out of bounds")

    checked_table(e_phoff, e_phnum, e_phentsize, 32, "program-header")
    checked_table(e_shoff, e_shnum, e_shentsize, 40, "section-header")

    phdrs = []
    for i in range(e_phnum):
        p = e_phoff + i * e_phentsize
        p_type, p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_flags, p_align = struct.unpack_from("<IIIIIIII", data, p)
        if p_type == 1 and (p_offset > len(data) or p_filesz > len(data) - p_offset):
            raise ValueError(f"PT_LOAD[{i}] file range is out of bounds")
        phdrs.append({"type": p_type, "offset": p_offset, "vaddr": p_vaddr,
                      "filesz": p_filesz, "memsz": p_memsz, "flags": p_flags,
                      "align": p_align})

    sections = []
    for i in range(e_shnum):
        p = e_shoff + i * e_shentsize
        name, stype, flags, addr, off, size, link, info, align, entsize = struct.unpack_from("<IIIIIIIIII", data, p)
        if stype != 8 and size and (off > len(data) or size > len(data) - off):
            raise ValueError(f"section[{i}] file range is out of bounds")
        sections.append({"index": i, "name_offset": name, "type": stype, "flags": flags,
                         "addr": addr, "offset": off, "size": size, "link": link,
                         "info": info, "align": align, "entsize": entsize})

    if sections and e_shstrndx != 0:
        if e_shstrndx >= len(sections):
            raise ValueError("ELF section-name string-table index is invalid")
        shstr = sections[e_shstrndx]
        if shstr["type"] == 8:
            raise ValueError("ELF section-name string table cannot be NOBITS")
        names = data[shstr["offset"]:shstr["offset"] + shstr["size"]]
        for sec in sections:
            n = sec["name_offset"]
            if n < len(names):
                end = names.find(b"\0", n)
                if end < 0:
                    end = len(names)
                sec["name"] = names[n:end].decode("utf-8", "replace")
            else:
                sec["name"] = ""
    else:
        for sec in sections:
            sec["name"] = ""

    symbols = []
    for sec in sections:
        if sec["type"] not in (2, 11):  # SYMTAB / DYNSYM
            continue
        stride = sec["entsize"] or 16
        if stride < 16 or sec["size"] % stride:
            raise ValueError(f"symbol table {sec['name']!r} has invalid entry size")
        if sec["link"] >= len(sections):
            raise ValueError(f"symbol table {sec['name']!r} has invalid string-table link")
        strsec = sections[sec["link"]]
        if strsec["type"] == 8:
            raise ValueError("symbol string table cannot be NOBITS")
        strings = data[strsec["offset"]:strsec["offset"] + strsec["size"]]
        for pos in range(sec["offset"], sec["offset"] + sec["size"], stride):
            st_name, st_value, st_size, st_info, st_other, st_shndx = struct.unpack_from("<IIIBBH", data, pos)
            if st_name < len(strings):
                end = strings.find(b"\0", st_name)
                if end < 0:
                    end = len(strings)
                name = strings[st_name:end].decode("utf-8", "replace")
            else:
                name = ""
            symbols.append({"table": sec["name"], "index": (pos - sec["offset"]) // stride,
                            "name": name, "value": st_value, "size": st_size,
                            "bind": st_info >> 4, "type": st_info & 0xF,
                            "visibility": st_other & 3, "shndx": st_shndx})

    relocations = []
    for sec in sections:
        if sec["type"] not in (4, 9):  # RELA / REL
            continue
        minimum = 12 if sec["type"] == 4 else 8
        stride = sec["entsize"] or minimum
        if stride < minimum or sec["size"] % stride:
            raise ValueError(f"relocation section {sec['name']!r} has invalid entry size")
        for pos in range(sec["offset"], sec["offset"] + sec["size"], stride):
            r_offset, r_info = struct.unpack_from("<II", data, pos)
            addend = struct.unpack_from("<i", data, pos + 8)[0] if sec["type"] == 4 else None
            relocations.append({"section": sec["name"], "offset": r_offset,
                                "symbol_index": r_info >> 8, "type": r_info & 0xFF,
                                "addend": addend})

    return {"type": e_type, "machine": e_machine, "entry": e_entry, "flags": e_flags,
            "program_headers": phdrs, "sections": sections,
            "symbols": symbols, "relocations": relocations}



def parse_elf32_dynamic(data: bytes, parsed: dict) -> dict:
    """Recover dynamic metadata without section headers, using PT_DYNAMIC/PT_LOAD."""
    loads = [p for p in parsed["program_headers"] if p["type"] == 1]
    dynamics = [p for p in parsed["program_headers"] if p["type"] == 2]
    if not dynamics:
        return {"present": False, "tags": {}, "needed": [], "symbols": [],
                "symbol_count": None, "relocations": [], "warnings": ["PT_DYNAMIC absent"]}

    def va_to_file(va: int, size: int = 1) -> int:
        for seg in loads:
            start, filesz = seg["vaddr"], seg["filesz"]
            if start <= va and size <= filesz and va - start <= filesz - size:
                return seg["offset"] + va - start
        raise ValueError(f"dynamic VA range 0x{va:X}+0x{size:X} is not file-backed")

    tags: dict[int, list[int]] = {}
    warnings = []
    entries_seen = 0
    for seg in dynamics:
        if seg["filesz"] > seg["memsz"] or seg["filesz"] % 8:
            raise ValueError("PT_DYNAMIC has invalid file/memory size")
        start, end = seg["offset"], seg["offset"] + seg["filesz"]
        if start > len(data) or end > len(data):
            raise ValueError("PT_DYNAMIC file range is out of bounds")
        terminated = False
        for pos in range(start, end, 8):
            tag, value = struct.unpack_from("<II", data, pos)
            entries_seen += 1
            if tag == 0:
                terminated = True
                break
            tags.setdefault(tag, []).append(value)
        if not terminated:
            warnings.append("PT_DYNAMIC segment has no DT_NULL terminator")

    def one(tag: int, default=None):
        vals = tags.get(tag)
        return vals[0] if vals else default

    strtab_va, strsz = one(5), one(10)
    strings = b""
    if strtab_va is not None and strsz is not None:
        strings = data[va_to_file(strtab_va, strsz):][:strsz]

    def dynstr(offset: int) -> str:
        if offset < 0 or offset >= len(strings):
            return ""
        end = strings.find(b"\0", offset)
        if end < 0:
            end = len(strings)
        return strings[offset:end].decode("utf-8", "replace")

    needed = [dynstr(x) for x in tags.get(1, [])]
    soname = dynstr(one(14, -1)) if one(14) is not None else None
    rpath = dynstr(one(15, -1)) if one(15) is not None else None
    runpath = dynstr(one(29, -1)) if one(29) is not None else None

    symtab_va, syment = one(6), one(11, 16)
    if syment < 16:
        raise ValueError("DT_SYMENT is smaller than ELF32 symbol size")
    symbol_count = None

    # SysV DT_HASH: nbucket, nchain, then buckets and chains.
    hash_va = one(4)
    if hash_va is not None:
        off = va_to_file(hash_va, 8)
        nbucket, nchain = struct.unpack_from("<II", data, off)
        total_words = 2 + nbucket + nchain
        va_to_file(hash_va, total_words * 4)
        symbol_count = nchain

    # GNU hash supports stripped binaries that omit section headers.
    gnu_hash_va = one(0x6FFFFEF5)
    if symbol_count is None and gnu_hash_va is not None:
        off = va_to_file(gnu_hash_va, 16)
        nbuckets, symoffset, bloom_size, bloom_shift = struct.unpack_from("<IIII", data, off)
        if bloom_size > (len(data) // 4) or nbuckets > (len(data) // 4):
            raise ValueError("DT_GNU_HASH dimensions are unreasonable")
        buckets_off = off + 16 + bloom_size * 4
        chains_off = buckets_off + nbuckets * 4
        if chains_off > len(data):
            raise ValueError("DT_GNU_HASH buckets exceed file bounds")
        max_symbol = symoffset - 1
        for i in range(nbuckets):
            bucket = struct.unpack_from("<I", data, buckets_off + i * 4)[0]
            if bucket == 0:
                continue
            if bucket < symoffset:
                raise ValueError("DT_GNU_HASH bucket precedes symoffset")
            idx = bucket
            for _ in range((len(data) - chains_off) // 4):
                chain_pos = chains_off + (idx - symoffset) * 4
                if chain_pos + 4 > len(data):
                    raise ValueError("DT_GNU_HASH chain exceeds file bounds")
                h = struct.unpack_from("<I", data, chain_pos)[0]
                max_symbol = max(max_symbol, idx)
                idx += 1
                if h & 1:
                    break
            else:
                raise ValueError("DT_GNU_HASH chain lacks terminator")
        symbol_count = max_symbol + 1 if max_symbol >= 0 else symoffset

    dynamic_symbols = []
    if symtab_va is not None and symbol_count is not None:
        if symbol_count > 2_000_000:
            raise ValueError("Dynamic symbol count exceeds safety limit")
        sym_off = va_to_file(symtab_va, symbol_count * syment)
        for idx in range(symbol_count):
            pos = sym_off + idx * syment
            st_name, st_value, st_size, st_info, st_other, st_shndx = struct.unpack_from("<IIIBBH", data, pos)
            sym_type = st_info & 0xF
            dynamic_symbols.append({
                "index": idx, "name": dynstr(st_name), "value": st_value,
                "address": st_value & ~1 if parsed.get("machine") == 40 else st_value,
                "thumb": bool(st_value & 1) if parsed.get("machine") == 40 and sym_type == 2 else False,
                "size": st_size, "bind": st_info >> 4, "type": sym_type,
                "visibility": st_other & 3, "shndx": st_shndx
            })
    elif symtab_va is not None:
        warnings.append("DT_SYMTAB present but no safe symbol count source (DT_HASH/DT_GNU_HASH)")

    # GNU symbol versioning: map versym indexes to verdef/vernaux names.
    version_map = {}
    version_warnings = []
    verdef_va, verdef_num = one(0x6FFFFFFC), one(0x6FFFFFFD, 0)
    if verdef_va is not None and verdef_num:
        cur = verdef_va
        for _ in range(min(verdef_num, 65536)):
            off = va_to_file(cur, 20)
            vd_version, vd_flags, vd_ndx, vd_cnt, vd_hash, vd_aux, vd_next = struct.unpack_from("<HHHHIII", data, off)
            if vd_version != 1 or vd_cnt == 0 or vd_aux < 20:
                raise ValueError("Malformed DT_VERDEF header/aux offset")
            aux_va = cur + vd_aux
            for aux_index in range(vd_cnt):
                aux_off = va_to_file(aux_va, 8)
                vda_name, vda_next = struct.unpack_from("<II", data, aux_off)
                if aux_index == 0:
                    version_map[vd_ndx & 0x7FFF] = {
                        "name": dynstr(vda_name), "kind": "definition", "flags": vd_flags}
                if aux_index + 1 < vd_cnt:
                    if vda_next < 8:
                        raise ValueError("DT_VERDEF auxiliary chain ended before vd_cnt")
                    aux_va += vda_next
            if _ + 1 < min(verdef_num, 65536):
                if vd_next < 20:
                    raise ValueError("DT_VERDEF chain ended before DT_VERDEFNUM")
                cur += vd_next
            elif vd_next:
                version_warnings.append("DT_VERDEF has trailing records beyond DT_VERDEFNUM")
        else:
            version_warnings.append("DT_VERDEF traversal reached safety limit")

    verneed_va, verneed_num = one(0x6FFFFFFE), one(0x6FFFFFFF, 0)
    if verneed_va is not None and verneed_num:
        cur = verneed_va
        for _ in range(min(verneed_num, 65536)):
            off = va_to_file(cur, 16)
            vn_version, vn_cnt, vn_file, vn_aux, vn_next = struct.unpack_from("<HHIII", data, off)
            if vn_version != 1 or vn_cnt == 0 or vn_aux < 16:
                raise ValueError("Malformed DT_VERNEED header/aux offset")
            aux_va = cur + vn_aux
            for aux_index in range(vn_cnt):
                aux_off = va_to_file(aux_va, 16)
                vna_hash, vna_flags, vna_other, vna_name, vna_next = struct.unpack_from("<IHHII", data, aux_off)
                version_map[vna_other & 0x7FFF] = {
                    "name": dynstr(vna_name), "kind": "requirement",
                    "library": dynstr(vn_file), "flags": vna_flags, "hash": vna_hash
                }
                if aux_index + 1 < vn_cnt:
                    if vna_next < 16:
                        raise ValueError("DT_VERNEED auxiliary chain ended before vn_cnt")
                    aux_va += vna_next
            if _ + 1 < min(verneed_num, 65536):
                if vn_next < 16:
                    raise ValueError("DT_VERNEED chain ended before DT_VERNEEDNUM")
                cur += vn_next
            elif vn_next:
                version_warnings.append("DT_VERNEED has trailing records beyond DT_VERNEEDNUM")
        else:
            version_warnings.append("DT_VERNEED traversal reached safety limit")

    versym_va = one(0x6FFFFFF0)
    if versym_va is not None and symbol_count is not None:
        versym_off = va_to_file(versym_va, symbol_count * 2)
        for idx, sym in enumerate(dynamic_symbols):
            raw_version = struct.unpack_from("<H", data, versym_off + idx * 2)[0]
            version_index = raw_version & 0x7FFF
            sym["version_index"] = version_index
            sym["version_hidden"] = bool(raw_version & 0x8000)
            sym["version"] = version_map.get(version_index, {}).get("name")
            sym["version_kind"] = version_map.get(version_index, {}).get("kind")

    relocations = []
    relocation_keys = set()
    duplicate_relocation_count = 0
    def parse_reloc_table(va, size, stride, rela, label):
        nonlocal duplicate_relocation_count
        if va is None or not size:
            return
        minimum = 12 if rela else 8
        stride = stride or minimum
        if stride < minimum or size % stride:
            raise ValueError(f"{label} has invalid entry size")
        off = va_to_file(va, size)
        for idx, pos in enumerate(range(off, off + size, stride)):
            r_offset, r_info = struct.unpack_from("<II", data, pos)
            addend = struct.unpack_from("<i", data, pos + 8)[0] if rela else None
            sym_idx, r_type = r_info >> 8, r_info & 0xFF
            sym_name = dynamic_symbols[sym_idx]["name"] if sym_idx < len(dynamic_symbols) else None
            arm_reloc_names = {
                2: "R_ARM_ABS32", 3: "R_ARM_REL32", 10: "R_ARM_THM_CALL",
                21: "R_ARM_GLOB_DAT", 22: "R_ARM_JUMP_SLOT",
                23: "R_ARM_RELATIVE", 28: "R_ARM_CALL", 29: "R_ARM_JUMP24",
                42: "R_ARM_PREL31"
            }
            target_file_offset = None
            implicit_addend = None
            target_value = None
            target_thumb = False
            try:
                target_file_offset = va_to_file(r_offset, 4)
                if not rela:
                    implicit_addend = struct.unpack_from("<I", data, target_file_offset)[0]
                    target_value = implicit_addend
                    target_thumb = bool(target_value & 1) if parsed.get("machine") == 40 else False
            except ValueError:
                pass
            relocation_key = (r_offset, r_info, addend)
            if relocation_key in relocation_keys:
                duplicate_relocation_count += 1
                continue
            relocation_keys.add(relocation_key)
            relocations.append({"table": label, "index": idx, "offset": r_offset,
                                "target_file_offset": target_file_offset,
                                "implicit_addend": implicit_addend,
                                "target_value": target_value, "target_thumb": target_thumb,
                                "symbol_index": sym_idx, "symbol": sym_name,
                                "type": r_type,
                                "type_name": arm_reloc_names.get(r_type, f"R_ARM_{r_type}") if parsed.get("machine") == 40 else f"ELF32_RELOC_{r_type}",
                                "addend": addend})

    parse_reloc_table(one(17), one(18, 0), one(19, 8), False, "DT_REL")
    parse_reloc_table(one(7), one(8, 0), one(9, 12), True, "DT_RELA")
    jmprel, pltrelsz, pltrel = one(23), one(2, 0), one(20)
    if jmprel is not None and pltrelsz:
        if pltrel == 17:
            parse_reloc_table(jmprel, pltrelsz, one(19, 8), False, "DT_JMPREL_REL")
        elif pltrel == 7:
            parse_reloc_table(jmprel, pltrelsz, one(9, 12), True, "DT_JMPREL_RELA")
        else:
            warnings.append(f"Unsupported DT_PLTREL value: {pltrel}")

    return {
        "present": True, "entries_seen": entries_seen,
        "tags": {f"0x{k:X}": v for k, v in tags.items()},
        "needed": needed, "soname": soname, "rpath": rpath, "runpath": runpath,
        "symbol_count": symbol_count, "symbols": dynamic_symbols,
        "relocations": relocations, "duplicate_relocation_count": duplicate_relocation_count, "warnings": warnings,
        "version_map": version_map, "version_warnings": version_warnings,
        "pltgot": one(3), "init": one(12), "fini": one(13),
        "init_array": one(25), "init_arraysz": one(27),
        "fini_array": one(26), "fini_arraysz": one(28),
        "flags": one(30), "flags_1": one(0x6FFFFFFB)
    }


def inspect_elf_inventory(job: dict) -> dict:
    path = Path(job.get("file_path") or os.environ.get("LQ_SO_PATH", str(DEFAULT_SO)))
    if not path.is_file():
        raise FileNotFoundError(f"ELF not found: {path}")
    data = path.read_bytes()
    parsed = parse_elf32(data)
    dynamic = parse_elf32_dynamic(data, parsed)
    loads = [p for p in parsed["program_headers"] if p["type"] == 1]
    dynsyms = [s for s in parsed["symbols"] if s["table"] == ".dynsym"]
    if not dynsyms:
        dynsyms = dynamic["symbols"]
    if not dynsyms:
        dynsyms = [s for s in parsed["symbols"] if "dynsym" in s["table"]]
    reloc_summary = {}
    for r in parsed["relocations"]:
        reloc_summary[r["section"]] = reloc_summary.get(r["section"], 0) + 1
    return {
        "task": "inspect_elf_inventory", "file": str(path), "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "elf_class": "ELF32", "endianness": "little",
        "type": parsed["type"], "machine": parsed["machine"],
        "entry": f"0x{parsed['entry']:08X}", "flags": f"0x{parsed['flags']:08X}",
        "load_segments": [
            {"index": i, "vaddr": f"0x{p['vaddr']:08X}",
             "file_offset": f"0x{p['offset']:X}", "file_size": p["filesz"],
             "memory_size": p["memsz"], "flags": p["flags"], "align": p["align"]}
            for i, p in enumerate(loads)
        ],
        "sections": [
            {"index": x["index"], "name": x["name"], "type": x["type"],
             "address": f"0x{x['addr']:08X}", "offset": f"0x{x['offset']:X}",
             "size": x["size"], "entry_size": x["entsize"]}
            for x in parsed["sections"]
        ],
        "dynamic_symbols": dynsyms[:2000],
        "dynamic_symbol_count": len(dynsyms),
        "relocation_counts": reloc_summary,
        "relocation_count": len(parsed["relocations"]),
        "dynamic": {"present": dynamic["present"], "needed": dynamic.get("needed", []),
                    "soname": dynamic.get("soname"), "rpath": dynamic.get("rpath"),
                    "runpath": dynamic.get("runpath"), "pltgot": dynamic.get("pltgot"),
                    "init": dynamic.get("init"), "fini": dynamic.get("fini"),
                    "init_array": dynamic.get("init_array"), "fini_array": dynamic.get("fini_array"),
                    "flags": dynamic.get("flags"), "flags_1": dynamic.get("flags_1"),
                    "symbol_count": dynamic.get("symbol_count"),
                    "symbols_recovered": len(dynamic.get("symbols", [])),
                    "symbol_versions": dynamic.get("version_map", {}),
                    "version_warnings": dynamic.get("version_warnings", []),
                    "relocations": dynamic.get("relocations", []),
                    "duplicate_relocation_count": dynamic.get("duplicate_relocation_count", 0),
                    "warnings": dynamic.get("warnings", [])},
        "note": "Combines section headers with PT_DYNAMIC recovery; dynamic metadata remains available when section headers are stripped."
    }


def decode_arm_branch(data: bytes, offset: int, address: int, mode: str) -> dict | None:
    """Decode only documented direct branch encodings; return None for other instructions."""
    if mode == "arm":
        if offset < 0 or offset + 4 > len(data) or address & 3:
            raise ValueError("ARM instruction is truncated or misaligned")
        insn = struct.unpack_from("<I", data, offset)[0]
        # ARM BLX (immediate): cond=1111, bits[27:25]=101; H is bit 24.
        if (insn & 0xFE000000) == 0xFA000000:
            imm24 = insn & 0x00FFFFFF
            imm = (imm24 << 2) | ((insn >> 23) & 0x2)
            if imm & (1 << 25):
                imm -= 1 << 26
            target = address + 8 + imm
            return {"address": address, "instruction": f"0x{insn:08X}",
                    "encoding": "ARM_BLX_IMM", "mnemonic": "blx",
                    "target": target & ~1, "target_mode": "thumb", "link": True}
        # B/BL immediate, condition field other than 0xF.
        if (insn & 0x0E000000) == 0x0A000000 and (insn >> 28) != 0xF:
            imm = insn & 0x00FFFFFF
            if imm & 0x00800000:
                imm -= 1 << 24
            target = address + 8 + (imm << 2)
            link = bool(insn & (1 << 24))
            cond = (insn >> 28) & 0xF
            return {"address": address, "instruction": f"0x{insn:08X}",
                    "encoding": "ARM_B_BL_IMM", "mnemonic": "bl" if link else "b",
                    "condition": cond, "target": target & ~3,
                    "target_mode": "arm", "link": link}
        return None
    if mode == "thumb":
        if offset < 0 or offset + 2 > len(data) or address & 1:
            raise ValueError("Thumb instruction is truncated or misaligned")
        hw = struct.unpack_from("<H", data, offset)[0]
        # 16-bit unconditional B T2.
        if (hw & 0xF800) == 0xE000:
            imm = hw & 0x07FF
            if imm & 0x0400:
                imm -= 0x0800
            target = address + 4 + (imm << 1)
            return {"address": address, "instruction": f"0x{hw:04X}",
                    "encoding": "THUMB16_B", "mnemonic": "b",
                    "target": target & ~1, "target_mode": "thumb", "link": False}
        # 16-bit conditional B; 0xE/0xF are not conditional branch conditions.
        if (hw & 0xF000) == 0xD000 and ((hw >> 8) & 0xF) < 0xE:
            imm = hw & 0xFF
            if imm & 0x80:
                imm -= 0x100
            target = address + 4 + (imm << 1)
            return {"address": address, "instruction": f"0x{hw:04X}",
                    "encoding": "THUMB16_B_COND", "mnemonic": "b.cond",
                    "condition": (hw >> 8) & 0xF, "target": target & ~1,
                    "target_mode": "thumb", "link": False}
        return None
    raise ValueError("mode must be 'arm' or 'thumb'")



def inspect_arm_symbol_branches(job: dict) -> dict:
    """Recover direct branch xrefs from sized STT_FUNC symbols, respecting ARM/Thumb state."""
    path = Path(job.get("file_path") or os.environ.get("LQ_SO_PATH", str(DEFAULT_SO)))
    if not path.is_file():
        raise FileNotFoundError(f"ELF not found: {path}")
    data = path.read_bytes()
    parsed = parse_elf32(data)
    if parsed.get("machine") != 40:
        raise ValueError("symbol branch recovery currently supports ELF machine ARM (40) only")
    max_functions = min(max(int(job.get("max_functions", 2000)), 1), 10000)
    max_total_bytes = min(max(int(job.get("max_total_bytes", 2 * 1024 * 1024)), 4096), 8 * 1024 * 1024)
    symbols = [s for s in parsed["symbols"]
               if s["type"] == 2 and s["shndx"] != 0 and s["size"] > 0 and s["value"] != 0]
    # Dynamic and full symbol tables may describe the same function; retain distinct ranges.
    unique = {}
    for sym in symbols:
        thumb = bool(sym["value"] & 1)
        start = sym["value"] & ~1
        key = (start, sym["size"], thumb)
        if key not in unique:
            unique[key] = sym
    candidates = sorted(unique.items(), key=lambda item: (item[0][0], item[0][1], item[0][2]))
    name_index = {}
    for (start, size, thumb), sym in candidates:
        name_index.setdefault(start, []).append(sym["name"])
    branches, scanned = [], 0
    skipped = {"empty_name": 0, "bad_alignment": 0, "not_file_backed_executable": 0,
               "budget": 0, "oversized": 0}
    analyzed_functions = []
    for (start, size, thumb), sym in candidates:
        if len(analyzed_functions) >= max_functions:
            skipped["budget"] += 1
            continue
        if size > 65536:
            skipped["oversized"] += 1
            continue
        mode = "thumb" if thumb else "arm"
        alignment = 2 if thumb else 4
        if start % alignment or size % alignment:
            skipped["bad_alignment"] += 1
            continue
        if scanned + size > max_total_bytes:
            skipped["budget"] += 1
            continue
        try:
            off = va_to_offset(data, start)
        except ValueError:
            skipped["not_file_backed_executable"] += 1
            continue
        end = start + size
        executable = any(p["type"] == 1 and (p["flags"] & 1)
                         and p["vaddr"] <= start and end <= p["vaddr"] + p["filesz"]
                         for p in parsed["program_headers"])
        if not executable or off + size > len(data):
            skipped["not_file_backed_executable"] += 1
            continue
        function_branches = []
        pos = 0
        while pos < size:
            if mode == "thumb":
                hw = struct.unpack_from("<H", data, off + pos)[0]
                if (hw & 0xF800) in (0xE800, 0xF000, 0xF800):
                    pos += 4
                    continue
            branch = decode_arm_branch(data, off + pos, start + pos, mode)
            if branch is not None:
                target = branch["target"]
                matches = []
                for target_start, target_size, target_thumb in unique:
                    if target_start <= target < target_start + target_size:
                        matches.extend(unique[(target_start, target_size, target_thumb)]["name"] for _ in (0,))
                branch["target_symbols"] = sorted(set(matches))[:16]
                branch["file_offset"] = f"0x{off + pos:X}"
                function_branches.append(branch)
            pos += alignment
        branches.extend(function_branches)
        analyzed_functions.append({
            "name": sym["name"], "aliases": sorted(set(name_index[start])),
            "start_va": f"0x{start:08X}", "size": size, "mode": mode,
            "file_offset": f"0x{off:X}", "branch_count": len(function_branches)
        })
        scanned += size
    return {
        "task": "inspect_arm_symbol_branches", "file": str(path), "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(), "function_count": len(analyzed_functions),
        "scanned_bytes": scanned, "branch_count": len(branches),
        "functions": analyzed_functions, "branches": branches, "skipped": skipped,
        "limits": {"max_functions": max_functions, "max_total_bytes": max_total_bytes},
        "limitations": [
            "Only sized STT_FUNC symbols are scanned; stripped/local unnamed functions may be absent.",
            "ARM/Thumb state is inferred from ELF symbol value bit 0 and validated by alignment.",
            "Only direct ARM B/BL/BLX-immediate and Thumb-16 B/conditional-B encodings are decoded.",
            "Indirect branches, Thumb-2 branches, data-flow references and complete control-flow recovery are not implemented."
        ]
    }


def inspect_arm_branches(job: dict) -> dict:
    """Linear-scan a caller-selected executable range in one explicit ARM/Thumb state."""
    path = Path(job.get("file_path") or os.environ.get("LQ_SO_PATH", str(DEFAULT_SO)))
    if not path.is_file():
        raise FileNotFoundError(f"ELF not found: {path}")
    mode = str(job.get("mode", "")).lower()
    if mode not in ("arm", "thumb"):
        raise ValueError("job.mode must explicitly be 'arm' or 'thumb'")
    start_va = int(str(job.get("start_va", "")), 0)
    size = int(job.get("size", 0))
    if size <= 0 or size > 65536:
        raise ValueError("size must be between 1 and 65536 bytes")
    alignment = 4 if mode == "arm" else 2
    if start_va % alignment or size % alignment:
        raise ValueError(f"{mode} range start and size must be {alignment}-byte aligned")
    data = path.read_bytes()
    parsed = parse_elf32(data)
    if parsed.get("machine") != 40:
        raise ValueError("branch scanner currently supports ELF machine ARM (40) only")
    off = va_to_offset(data, start_va)
    end_va = start_va + size
    executable = [p for p in parsed["program_headers"]
                  if p["type"] == 1 and (p["flags"] & 1)
                  and p["vaddr"] <= start_va
                  and end_va <= p["vaddr"] + p["filesz"]]
    if not executable:
        raise ValueError("requested range is not wholly inside one file-backed executable PT_LOAD")
    if off + size > len(data):
        raise ValueError("requested range exceeds file bounds")
    step = alignment
    branches = []
    unknown_wide_thumb = 0
    pos = 0
    while pos < size:
        if mode == "thumb":
            hw = struct.unpack_from("<H", data, off + pos)[0]
            # Do not decode the two halfwords of a Thumb-2 instruction independently.
            if (hw & 0xF800) in (0xE800, 0xF000, 0xF800):
                unknown_wide_thumb += 1
                pos += 4
                continue
        branch = decode_arm_branch(data, off + pos, start_va + pos, mode)
        if branch is not None:
            branch["file_offset"] = f"0x{off + pos:X}"
            branches.append(branch)
        pos += step
    return {
        "task": "inspect_arm_branches", "file": str(path),
        "size": len(data), "sha256": hashlib.sha256(data).hexdigest(),
        "range": {"start_va": f"0x{start_va:08X}", "size": size,
                  "file_offset": f"0x{off:X}", "mode": mode},
        "branch_count": len(branches), "branches": branches,
        "skipped_thumb32_instruction_count": unknown_wide_thumb,
        "limitations": [
            "Only ARM B/BL, ARM BLX immediate, Thumb-16 B and conditional B are decoded.",
            "Thumb-2 branches, indirect branches, computed targets, literal pools and data/code ambiguity are not resolved.",
            "Linear scan assumes the caller-selected range is code in one instruction-set state."
        ]
    }


def inspect_elf_va(job: dict) -> dict:
    path = Path(job.get("file_path") or os.environ.get("LQ_SO_PATH", str(DEFAULT_SO)))
    va = int(str(job.get("va", "0xCEC98")), 0)
    if not path.is_file():
        raise FileNotFoundError(f"ELF not found: {path}")
    data = path.read_bytes()
    off = va_to_offset(data, va)
    raw = data[off:off+32]
    if len(raw) < 4:
        raise ValueError("Not enough bytes at target VA")
    word = struct.unpack_from("<I", data, off)[0]
    target = word & ~1
    return {
        "task": "inspect_elf_va", "file": str(path), "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "elf_class": "ELF32", "endianness": "little",
        "va": f"0x{va:08X}", "file_offset": f"0x{off:X}",
        "bytes_32": raw.hex(" "), "u32_le": f"0x{word:08X}",
        "thumb_bit": bool(word & 1), "candidate_target": f"0x{target:08X}",
        "note": "Candidate pointer only; validate target mapping and ARM/Thumb state before disassembly."
    }



def inspect_reloc_xrefs(job: dict) -> dict:
    """Inspect ELF32 REL/RELA entries and literal data references to a target VA."""
    path = Path(job.get("file_path") or os.environ.get("LQ_SO_PATH", str(DEFAULT_SO)))
    target = int(str(job.get("va", "0xCEC98")), 0)
    if not path.is_file():
        raise FileNotFoundError(f"ELF not found: {path}")
    data = path.read_bytes()
    if len(data) < 52 or data[:4] != b"\x7fELF" or data[4] != 1 or data[5] != 1:
        raise ValueError("Expected ELF32 little-endian")
    e_phoff = struct.unpack_from("<I", data, 28)[0]
    e_shoff = struct.unpack_from("<I", data, 32)[0]
    e_phentsize, e_phnum = struct.unpack_from("<HH", data, 42)
    e_shentsize, e_shnum, e_shstrndx = struct.unpack_from("<HHH", data, 46)

    loads = []
    for i in range(e_phnum):
        p = e_phoff + i * e_phentsize
        p_type, p_offset, p_vaddr, _, p_filesz, _, _, _ = struct.unpack_from("<IIIIIIII", data, p)
        if p_type == 1:
            loads.append((p_vaddr, p_offset, p_filesz))

    def off_to_va(off):
        for va0, off0, size in loads:
            if off0 <= off < off0 + size:
                return va0 + off - off0
        return None

    sections = []
    for i in range(e_shnum):
        p = e_shoff + i * e_shentsize
        sections.append(struct.unpack_from("<IIIIIIIIII", data, p))
    shstr = b""
    if e_shstrndx < len(sections):
        s = sections[e_shstrndx]
        shstr = data[s[4]:s[4] + s[5]]

    def secname(no):
        if no >= len(shstr):
            return ""
        end = shstr.find(b"\0", no)
        if end < 0:
            end = len(shstr)
        return shstr[no:end].decode("utf-8", "replace")

    relocations = []
    for idx, s in enumerate(sections):
        name_off, stype, flags, addr, off, size, link, info, align, entsize = s
        if stype not in (4, 9):  # SHT_RELA / SHT_REL
            continue
        stride = entsize or (12 if stype == 4 else 8)
        if stride < (12 if stype == 4 else 8):
            continue
        for pos in range(off, min(off + size, len(data)), stride):
            if pos + (12 if stype == 4 else 8) > len(data):
                break
            r_offset, r_info = struct.unpack_from("<II", data, pos)
            addend = struct.unpack_from("<i", data, pos + 8)[0] if stype == 4 else None
            if r_offset == target or target <= r_offset < target + 4:
                relocations.append({
                    "section": secname(name_off), "type": "RELA" if stype == 4 else "REL",
                    "r_offset": f"0x{r_offset:08X}",
                    "symbol_index": r_info >> 8, "relocation_type": r_info & 0xFF,
                    "addend": addend
                })

    needle = struct.pack("<I", target)
    refs = []
    start = 0
    while len(refs) < 256:
        hit = data.find(needle, start)
        if hit < 0:
            break
        refs.append({
            "file_offset": f"0x{hit:X}",
            "source_va": (f"0x{off_to_va(hit):08X}" if off_to_va(hit) is not None else None),
            "context": data[max(0, hit - 8):min(len(data), hit + 12)].hex(" ")
        })
        start = hit + 1

    return {
        "task": "inspect_reloc_xrefs", "file": str(path), "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "target_va": f"0x{target:08X}",
        "relocations_at_target": relocations,
        "literal_pointer_references": refs,
        "literal_reference_count_capped": len(refs),
        "note": "Raw 32-bit literal matches only; does not detect ARM/Thumb PC-relative, ADR, MOVW/MOVT, or computed references."
    }

HANDLERS = {"inspect_elf_va": inspect_elf_va, "inspect_reloc_xrefs": inspect_reloc_xrefs, "inspect_elf_inventory": inspect_elf_inventory, "inspect_arm_branches": inspect_arm_branches, "inspect_arm_symbol_branches": inspect_arm_symbol_branches}

def persist_runtime_state(job_id: str, status: str, detail: str = ""):
    """Best-effort durable heartbeat/checkpoint; Drive survives Colab runtime resets."""
    roots = [Path("/content/drive/MyDrive/LQ_ANALYSIS/WORK/MOBA_MAP_STATE"), Path("/content/moba_map_state")]
    payload = {
        "job_id": job_id, "status": status, "detail": detail[:1000],
        "updated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "worker_pid": os.getpid()
    }
    for root in roots:
        try:
            root.mkdir(parents=True, exist_ok=True)
            target = root / ("checkpoint.json" if status != "heartbeat" else "heartbeat.json")
            temp = target.with_suffix(target.suffix + ".tmp")
            temp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
            os.replace(temp, target)
            if str(root).startswith("/content/drive/"):
                return
        except (OSError, PermissionError):
            continue

def validate_job(job: dict) -> tuple[str, str]:
    """Validate queue metadata before changing its status or touching result paths."""
    import re
    job_id = str(job.get("id", "")).strip()
    task = str(job.get("task", "")).strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", job_id) or job_id in (".", ".."):
        raise ValueError(f"Invalid job id: {job_id!r}")
    if task not in HANDLERS:
        raise ValueError(f"Unsupported task: {task!r}")
    return job_id, task


def claim_job(job: dict, job_sha: str) -> tuple[dict, str] | None:
    """Atomically claim a pending/stale job; reconcile ambiguous PUT outcomes."""
    now = int(time.time())
    status = job.get("status")
    lease_until = int(job.get("lease_until", 0) or 0)
    if status == "processing" and lease_until > now:
        return None
    if status not in ("pending", "processing"):
        return None

    # Reject malformed queue records before taking a lease.
    job_id, task = validate_job(job)
    worker_id = f"colab-{os.getpid()}-{int(time.time())}"
    claimed = dict(job)
    claimed.update({
        "status": "processing", "worker_id": worker_id,
        "claimed_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "lease_until": now + max(60, int(os.environ.get("JOB_LEASE_SECONDS", "3600")))
    })
    body = json.dumps(claimed, indent=2) + "\n"
    try:
        result = put_text("controller/job.json", body, f"worker: claim {job_id}", job_sha)
        return claimed, result.get("content", {}).get("sha", "")
    except Exception as write_error:
        # A timeout can happen after GitHub committed the PUT. Read-after-write
        # distinguishes that case from a genuine competing claim.
        try:
            current_raw, current_sha = get_text("controller/job.json")
            current = json.loads(current_raw)
            if current.get("id") == job_id and current.get("worker_id") == worker_id:
                print(f"[worker] reconciled ambiguous claim for {job_id}")
                return current, current_sha
        except Exception:
            pass
        if isinstance(write_error, RuntimeError) and (
            "GitHub API 409" in str(write_error) or "GitHub API 422" in str(write_error)
        ):
            print("[worker] job claim lost to another worker; will poll again")
            return None
        raise
def load_existing_result(job_id: str) -> dict | None:
    try:
        raw, _ = get_text(f"results/{job_id}.json")
        obj = json.loads(raw)
        return obj if obj.get("job_id") == job_id and obj.get("status") in ("success", "error") else None
    except RuntimeError as e:
        if "GitHub API 404" in str(e):
            return None
        raise

def main():
    print(f"[worker] repo={OWNER}/{REPO} branch={BRANCH} poll={POLL_SECONDS}s")
    persist_runtime_state("", "started", "worker booted")
    print(f"[worker] binary={os.environ.get('LQ_SO_PATH', str(DEFAULT_SO))}")
    cycles = 0
    while MAX_CYCLES == 0 or cycles < MAX_CYCLES:
        cycles += 1
        persist_runtime_state("", "heartbeat", f"poll cycle {cycles}")
        try:
            raw, job_sha = get_text("controller/job.json")
            job = json.loads(raw)
            status = job.get("status")
            if status in ("pending", "processing"):
                # Validate before attempting a claim; malformed jobs stay visible
                # in their original state instead of consuming a one-hour lease.
                try:
                    job_id, task = validate_job(job)
                except ValueError as invalid:
                    print(f"[worker] refusing invalid queue item: {invalid}", file=sys.stderr)
                    job_id = task = ""
                if job_id:
                    claimed_pair = claim_job(job, job_sha)
                    if claimed_pair is None:
                        print(f"[worker] idle; job status={status!r}")
                    else:
                        claimed, _ = claimed_pair
                        print(f"[worker] claimed job={job_id} task={task}")
                        persist_runtime_state(job_id, "processing", f"task={task}")
                        result = load_existing_result(job_id)
                        if result is not None:
                            print(f"[worker] recovered existing result for {job_id}; skipping re-execution")
                        else:
                            try:
                                result = {"job_id": job_id, "status": "success",
                                          "result": HANDLERS[task](claimed)}
                            except Exception as e:
                                result = {"job_id": job_id, "status": "error", "error": repr(e),
                                          "traceback": traceback.format_exc()[-12000:]}
                            result_text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
                            put_text(f"results/{job_id}.json", result_text, f"worker: result {job_id}")

                        # Finalize only if this worker still owns the latest queue record.
                        current_raw, current_sha = get_text("controller/job.json")
                        current = json.loads(current_raw)
                        if current.get("id") != job_id or current.get("worker_id") != claimed.get("worker_id"):
                            print(f"[worker] lease ownership changed for {job_id}; result is durable, queue unchanged")
                        else:
                            current["status"] = "done" if result["status"] == "success" else "error"
                            current["result_path"] = f"results/{job_id}.json"
                            current["completed_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
                            current.pop("lease_until", None)
                            put_text("controller/job.json", json.dumps(current, indent=2) + "\n",
                                     f"worker: mark {job_id} {current['status']}", current_sha)
                        persist_runtime_state(job_id, result["status"], f"result_path=results/{job_id}.json")
                        print(f"[worker] completed {job_id}: {result['status']}")
            else:
                print(f"[worker] idle; job status={status!r}")
        except KeyboardInterrupt:
            print("\n[worker] stopped by user")
            break
        except Exception as e:
            print(f"[worker] cycle error: {e}", file=sys.stderr)
        if MAX_CYCLES == 0 or cycles < MAX_CYCLES:
            time.sleep(POLL_SECONDS)
if __name__ == "__main__":
    main()
