#!/usr/bin/env python3
"""Offline regression tests for controller/worker.py (stdlib only)."""
from __future__ import annotations
import os
import runpy
import struct
import unittest

os.environ.setdefault("GITHUB_TOKEN", "offline-test-token")
W = runpy.run_path(__file__.replace("test_worker.py", "worker.py"), run_name="moba_worker_test")

class WorkerTests(unittest.TestCase):
    def test_va_to_offset_maps_file_backed_load_segment(self):
        data = bytearray(0x140)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HH", data, 42, 32, 1)
        struct.pack_into("<IIIIIIII", data, 52, 1, 0x100, 0x1000, 0, 0x40, 0x40, 5, 0x1000)
        self.assertEqual(W["va_to_offset"](bytes(data), 0x1020), 0x120)

    def test_va_to_offset_rejects_out_of_bounds_program_header_table(self):
        data = bytearray(64)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 28, 60)
        struct.pack_into("<HH", data, 42, 32, 1)
        with self.assertRaisesRegex(ValueError, "table is out of bounds"):
            W["va_to_offset"](bytes(data), 0x1000)

    def test_va_to_offset_rejects_out_of_bounds_segment(self):
        data = bytearray(0x80)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HH", data, 42, 32, 1)
        struct.pack_into("<IIIIIIII", data, 52, 1, 0x70, 0x1000, 0, 0x40, 0x40, 5, 0x1000)
        with self.assertRaisesRegex(ValueError, "file range is out of bounds"):
            W["va_to_offset"](bytes(data), 0x1000)

    def test_parse_elf32_reads_dynsym_and_sections(self):
        data = bytearray(320)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<HH", data, 16, 3, 40)
        struct.pack_into("<I", data, 24, 0x1000)
        struct.pack_into("<I", data, 32, 52)
        struct.pack_into("<HHHHHH", data, 40, 52, 32, 0, 40, 4, 3)
        # .dynstr
        data[212:217] = b"\0foo\0"
        # .dynsym: null symbol + global function named "foo"
        struct.pack_into("<IIIBBH", data, 220, 0, 0, 0, 0, 0, 0)
        struct.pack_into("<IIIBBH", data, 236, 1, 0x1234, 4, 0x12, 0, 1)
        names = b"\0.dynstr\0.dynsym\0.shstrtab\0"
        data[252:252 + len(names)] = names
        struct.pack_into("<IIIIIIIIII", data, 92, 1, 3, 0, 0, 212, 5, 0, 0, 1, 0)
        struct.pack_into("<IIIIIIIIII", data, 132, 9, 11, 0, 0, 220, 32, 1, 0, 4, 16)
        struct.pack_into("<IIIIIIIIII", data, 172, 17, 3, 0, 0, 252, len(names), 0, 0, 1, 0)
        parsed = W["parse_elf32"](bytes(data))
        self.assertEqual(parsed["machine"], 40)
        self.assertEqual(parsed["sections"][2]["name"], ".dynsym")
        self.assertEqual(parsed["symbols"][1]["name"], "foo")
        self.assertEqual(parsed["symbols"][1]["value"], 0x1234)

    def test_pt_dynamic_recovers_stripped_dynsym_needed_and_rel(self):
        data = bytearray(0x300)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<HH", data, 16, 3, 40)
        struct.pack_into("<I", data, 24, 0x1000)
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HHHHHH", data, 40, 52, 32, 2, 40, 0, 0)
        # PT_LOAD maps the whole file at VA 0x1000; PT_DYNAMIC at file +0x100.
        struct.pack_into("<IIIIIIII", data, 52, 1, 0, 0x1000, 0, len(data), len(data), 6, 0x1000)
        struct.pack_into("<IIIIIIII", data, 84, 2, 0x100, 0x1100, 0, 64, 64, 6, 4)
        entries = [
            (5, 0x1180), (10, 18), (6, 0x11A0), (11, 16),
            (4, 0x11C0), (1, 9), (14, 1), (17, 0x11E0), (18, 8), (19, 8), (0, 0)
        ]
        # 11 dynamic entries => update PT_DYNAMIC lengths.
        struct.pack_into("<II", data, 84 + 16, 0, 0) if False else None
        struct.pack_into("<I", data, 84 + 16, len(entries) * 8)
        struct.pack_into("<I", data, 84 + 20, len(entries) * 8)
        for i, pair in enumerate(entries):
            struct.pack_into("<II", data, 0x100 + i * 8, *pair)
        strings = b"\0libc.so\0libm.so\0"
        data[0x180:0x180 + len(strings)] = strings
        struct.pack_into("<IIIBBH", data, 0x1A0, 0, 0, 0, 0, 0, 0)
        struct.pack_into("<IIIBBH", data, 0x1B0, 1, 0, 0, 0x12, 0, 0)
        struct.pack_into("<II", data, 0x1C0, 1, 2)  # SysV hash: nchain=2
        struct.pack_into("<II", data, 0x1E0, 0x2000, (1 << 8) | 22)
        parsed = W["parse_elf32"](bytes(data))
        dynamic = W["parse_elf32_dynamic"](bytes(data), parsed)
        self.assertTrue(dynamic["present"])
        self.assertEqual(dynamic["needed"], ["libm.so"])
        self.assertEqual(dynamic["soname"], "libc.so")
        self.assertEqual(dynamic["symbol_count"], 2)
        self.assertEqual(dynamic["symbols"][1]["name"], "libc.so")
        self.assertEqual(len(dynamic["relocations"]), 1)
        self.assertEqual(dynamic["relocations"][0]["type"], 22)

    def test_pt_dynamic_gnu_hash_and_plt_relocation(self):
        data = bytearray(0x300)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<HH", data, 16, 3, 40)
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HHHHHH", data, 40, 52, 32, 2, 40, 0, 0)
        struct.pack_into("<IIIIIIII", data, 52, 1, 0, 0x1000, 0, len(data), len(data), 6, 0x1000)
        struct.pack_into("<IIIIIIII", data, 84, 2, 0x100, 0x1100, 0, 96, 96, 6, 4)
        entries = [(5, 0x1180), (10, 6), (6, 0x11A0), (11, 16),
                   (0x6FFFFEF5, 0x11C0), (17, 0x11E0), (18, 8), (19, 8),
                   (23, 0x11E0), (2, 8), (20, 17), (0, 0)]
        for i, pair in enumerate(entries):
            struct.pack_into("<II", data, 0x100 + i * 8, *pair)
        data[0x180:0x186] = b"\0func\0"
        struct.pack_into("<IIIBBH", data, 0x1A0, 0, 0, 0, 0, 0, 0)
        struct.pack_into("<IIIBBH", data, 0x1B0, 1, 0x2223, 8, 0x12, 0, 1)
        # GNU hash: one bucket, first hashed symbol index 1, one bloom word.
        struct.pack_into("<IIII", data, 0x1C0, 1, 1, 1, 5)
        struct.pack_into("<I", data, 0x1D0, 0xFFFFFFFF)
        struct.pack_into("<I", data, 0x1D4, 1)
        struct.pack_into("<I", data, 0x1D8, 0x12345679)  # low bit terminates chain
        struct.pack_into("<I", data, 0x200, 0x2223)
        struct.pack_into("<II", data, 0x1E0, 0x1200, (1 << 8) | 22)
        parsed = W["parse_elf32"](bytes(data))
        dynamic = W["parse_elf32_dynamic"](bytes(data), parsed)
        self.assertEqual(dynamic["symbol_count"], 2)
        self.assertEqual(dynamic["symbols"][1]["name"], "func")
        self.assertEqual(dynamic["relocations"][0]["type_name"], "R_ARM_JUMP_SLOT")
        self.assertEqual(dynamic["relocations"][0]["symbol"], "func")
        self.assertEqual(dynamic["relocations"][0]["target_file_offset"], 0x200)
        self.assertEqual(dynamic["relocations"][0]["target_value"], 0x2223)
        self.assertEqual(len(dynamic["relocations"]), 1)
        self.assertEqual(dynamic["duplicate_relocation_count"], 1)
        self.assertTrue(dynamic["relocations"][0]["target_thumb"])
        self.assertTrue(dynamic["symbols"][1]["thumb"])
        self.assertEqual(dynamic["symbols"][1]["address"], 0x2222)

    def test_gnu_symbol_version_definition_is_attached(self):
        data = bytearray(0x300)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<HH", data, 16, 3, 40)
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HHHHHH", data, 40, 52, 32, 2, 40, 0, 0)
        struct.pack_into("<IIIIIIII", data, 52, 1, 0, 0x1000, 0, len(data), len(data), 6, 0x1000)
        struct.pack_into("<IIIIIIII", data, 84, 2, 0x100, 0x1100, 0, 64, 64, 6, 4)
        entries = [(5, 0x1180), (10, 11), (6, 0x11A0), (11, 16),
                   (4, 0x11C0), (0x6FFFFFF0, 0x11D0),
                   (0x6FFFFFFC, 0x11E0), (0x6FFFFFFD, 1), (0, 0)]
        struct.pack_into("<I", data, 84 + 16, len(entries) * 8)
        struct.pack_into("<I", data, 84 + 20, len(entries) * 8)
        for i, pair in enumerate(entries):
            struct.pack_into("<II", data, 0x100 + i * 8, *pair)
        data[0x180:0x18B] = b"\0foo\0VER_1\0"
        struct.pack_into("<IIIBBH", data, 0x1A0, 0, 0, 0, 0, 0, 0)
        struct.pack_into("<IIIBBH", data, 0x1B0, 1, 0x2222, 4, 0x12, 0, 1)
        struct.pack_into("<II", data, 0x1C0, 1, 2)
        struct.pack_into("<HH", data, 0x1D0, 0, 2)
        struct.pack_into("<HHHHIII", data, 0x1E0, 1, 0, 2, 1, 0, 20, 0)
        struct.pack_into("<II", data, 0x1F4, 5, 0)
        parsed = W["parse_elf32"](bytes(data))
        dynamic = W["parse_elf32_dynamic"](bytes(data), parsed)
        self.assertEqual(dynamic["version_map"][2]["name"], "VER_1")
        self.assertEqual(dynamic["symbols"][1]["version"], "VER_1")
        self.assertEqual(dynamic["symbols"][1]["version_kind"], "definition")

    def test_gnu_symbol_version_requirement_is_attached(self):
        data = bytearray(0x300)
        data[:4] = bytes([0x7f]) + b"ELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<HH", data, 16, 3, 40)
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HHHHHH", data, 40, 52, 32, 2, 40, 0, 0)
        struct.pack_into("<IIIIIIII", data, 52, 1, 0, 0x1000, 0, len(data), len(data), 6, 0x1000)
        struct.pack_into("<IIIIIIII", data, 84, 2, 0x100, 0x1100, 0, 80, 80, 6, 4)
        entries = [(5, 0x1180), (10, 24), (6, 0x11A0), (11, 16),
                   (4, 0x11C0), (0x6FFFFFF0, 0x11D0),
                   (0x6FFFFFFE, 0x11E0), (0x6FFFFFFF, 1), (0, 0)]
        struct.pack_into("<I", data, 84 + 16, len(entries) * 8)
        struct.pack_into("<I", data, 84 + 20, len(entries) * 8)
        for i, pair in enumerate(entries):
            struct.pack_into("<II", data, 0x100 + i * 8, *pair)
        strings = b"\0func\0GLIBC_2.0\0libc.so\0"
        data[0x180:0x180 + len(strings)] = strings
        struct.pack_into("<IIIBBH", data, 0x1A0, 0, 0, 0, 0, 0, 0)
        struct.pack_into("<IIIBBH", data, 0x1B0, 1, 0x2222, 4, 0x12, 0, 1)
        struct.pack_into("<II", data, 0x1C0, 1, 2)
        struct.pack_into("<HH", data, 0x1D0, 0, 3)
        struct.pack_into("<HHIII", data, 0x1E0, 1, 1, 16, 16, 0)
        struct.pack_into("<IHHII", data, 0x1F0, 0x1234, 0, 3, 6, 0)
        parsed = W["parse_elf32"](bytes(data))
        dynamic = W["parse_elf32_dynamic"](bytes(data), parsed)
        self.assertEqual(dynamic["version_map"][3]["name"], "GLIBC_2.0")
        self.assertEqual(dynamic["version_map"][3]["library"], "libc.so")
        self.assertEqual(dynamic["symbols"][1]["version"], "GLIBC_2.0")
        self.assertEqual(dynamic["symbols"][1]["version_kind"], "requirement")

    def test_gnu_verneed_rejects_broken_auxiliary_chain(self):
        data = bytearray(0x300)
        data[:4] = bytes([0x7f]) + b"ELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<HH", data, 16, 3, 40)
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HHHHHH", data, 40, 52, 32, 2, 40, 0, 0)
        struct.pack_into("<IIIIIIII", data, 52, 1, 0, 0x1000, 0, len(data), len(data), 6, 0x1000)
        struct.pack_into("<IIIIIIII", data, 84, 2, 0x100, 0x1100, 0, 64, 64, 6, 4)
        entries = [(5, 0x1180), (10, 22), (0x6FFFFFFE, 0x11E0), (0x6FFFFFFF, 1),
                   (0, 0)]
        struct.pack_into("<I", data, 84 + 16, len(entries) * 8)
        struct.pack_into("<I", data, 84 + 20, len(entries) * 8)
        for i, pair in enumerate(entries):
            struct.pack_into("<II", data, 0x100 + i * 8, *pair)
        data[0x180:0x180 + 22] = b"\0func\0GLIBC_2.0\0libc.so\0"
        struct.pack_into("<HHIII", data, 0x1E0, 1, 2, 17, 16, 0)
        struct.pack_into("<IHHII", data, 0x1F0, 0x1234, 0, 3, 7, 0)
        parsed = W["parse_elf32"](bytes(data))
        with self.assertRaisesRegex(ValueError, "auxiliary chain ended before vn_cnt"):
            W["parse_elf32_dynamic"](bytes(data), parsed)

    def test_pt_dynamic_rejects_unmapped_dynamic_va(self):
        data = bytearray(0x100)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<HH", data, 16, 3, 40)
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HHHHHH", data, 40, 52, 32, 1, 40, 0, 0)
        struct.pack_into("<IIIIIIII", data, 52, 2, 0x80, 0x9000, 0, 24, 24, 6, 4)
        struct.pack_into("<II", data, 0x80, 5, 0xA000)  # DT_STRTAB points outside PT_LOAD
        struct.pack_into("<II", data, 0x88, 10, 1)     # DT_STRSZ activates mapping
        struct.pack_into("<II", data, 0x90, 0, 0)
        parsed = W["parse_elf32"](bytes(data))
        with self.assertRaisesRegex(ValueError, "not file-backed"):
            W["parse_elf32_dynamic"](bytes(data), parsed)

    def test_parse_elf32_rejects_out_of_bounds_section(self):
        data = bytearray(128)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 32, 52)
        struct.pack_into("<HHHHHH", data, 40, 52, 32, 0, 40, 1, 0)
        struct.pack_into("<IIIIIIIIII", data, 52, 0, 1, 0, 0, 120, 32, 0, 0, 1, 0)
        with self.assertRaisesRegex(ValueError, "section\\[0\\] file range"):
            W["parse_elf32"](bytes(data))

    def test_va_to_offset_rejects_unmapped_va(self):
        data = bytearray(0x100)
        data[:4] = b"\x7fELF"
        data[4], data[5] = 1, 1
        struct.pack_into("<I", data, 28, 52)
        struct.pack_into("<HH", data, 42, 32, 0)
        with self.assertRaises(ValueError):
            W["va_to_offset"](bytes(data), 0x1000)

    def test_claim_job_uses_sha_conditional_write(self):
        original = W["claim_job"].__globals__["put_text"]
        seen = {}
        try:
            def fake_put(path, content, message, sha):
                seen.update(path=path, content=content, sha=sha)
                return {"content": {"sha": "new-blob"}}
            W["claim_job"].__globals__["put_text"] = fake_put
            job = {"id": "unit-1", "task": "inspect_elf_va", "status": "pending"}
            claimed, result_sha = W["claim_job"](job, "old-blob")
            self.assertEqual(seen["path"], "controller/job.json")
            self.assertEqual(seen["sha"], "old-blob")
            self.assertEqual(claimed["status"], "processing")
            self.assertEqual(result_sha, "new-blob")
            self.assertGreater(claimed["lease_until"], 0)
        finally:
            W["claim_job"].__globals__["put_text"] = original

    def test_live_lease_is_not_stolen(self):
        job = {"id": "unit-2", "status": "processing", "lease_until": 4102444800}
        self.assertIsNone(W["claim_job"](job, "sha"))

    def test_invalid_job_is_rejected_before_claim_write(self):
        original = W["claim_job"].__globals__["put_text"]
        try:
            def forbidden(*args, **kwargs):
                raise AssertionError("invalid job must not be written")
            W["claim_job"].__globals__["put_text"] = forbidden
            with self.assertRaises(ValueError):
                W["claim_job"]({"id": "../escape", "task": "inspect_elf_va", "status": "pending"}, "sha")
            with self.assertRaises(ValueError):
                W["claim_job"]({"id": "bad-task", "task": "exec", "status": "pending"}, "sha")
        finally:
            W["claim_job"].__globals__["put_text"] = original

    def test_expired_lease_can_be_reclaimed(self):
        original = W["claim_job"].__globals__["put_text"]
        try:
            W["claim_job"].__globals__["put_text"] = lambda *a, **k: {"content": {"sha": "new"}}
            job = {"id": "stale-1", "task": "inspect_elf_va", "status": "processing", "lease_until": 1}
            claimed, _ = W["claim_job"](job, "old")
            self.assertEqual(claimed["status"], "processing")
            self.assertNotEqual(claimed.get("worker_id"), job.get("worker_id"))
        finally:
            W["claim_job"].__globals__["put_text"] = original

    def test_ambiguous_claim_is_reconciled_after_readback(self):
        g = W["claim_job"].__globals__
        old_put, old_get = g["put_text"], g["get_text"]
        captured = {}
        try:
            def uncertain_put(path, content, message, sha):
                captured["job"] = __import__("json").loads(content)
                raise TimeoutError("response lost after server commit")
            def readback(path):
                return __import__("json").dumps(captured["job"]), "committed-sha"
            g["put_text"], g["get_text"] = uncertain_put, readback
            claimed, sha = W["claim_job"](
                {"id": "ambiguous-1", "task": "inspect_elf_va", "status": "pending"}, "old-sha")
            self.assertEqual(claimed["worker_id"], captured["job"]["worker_id"])
            self.assertEqual(sha, "committed-sha")
        finally:
            g["put_text"], g["get_text"] = old_put, old_get

    def test_conflicting_claim_is_not_taken(self):
        g = W["claim_job"].__globals__
        old_put, old_get = g["put_text"], g["get_text"]
        try:
            g["put_text"] = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("GitHub API 409: conflict"))
            g["get_text"] = lambda path: ('{"id":"race-1","status":"processing","worker_id":"other","lease_until":4102444800}', "other-sha")
            self.assertIsNone(W["claim_job"](
                {"id": "race-1", "task": "inspect_elf_va", "status": "pending"}, "old-sha"))
        finally:
            g["put_text"], g["get_text"] = old_put, old_get

    def test_existing_result_is_reused(self):
        original = W["load_existing_result"].__globals__["get_text"]
        try:
            W["load_existing_result"].__globals__["get_text"] = lambda path: ('{"job_id":"unit-3","status":"success","result":{"ok":true}}', "sha")
            result = W["load_existing_result"]("unit-3")
            self.assertEqual(result["result"]["ok"], True)
        finally:
            W["load_existing_result"].__globals__["get_text"] = original


    def test_arm_branch_decoder_b_bl_and_blx(self):
        raw = struct.pack("<III", 0xEA000001, 0xEBFFFFFE, 0xFA000000)
        b = W["decode_arm_branch"](raw, 0, 0x1000, "arm")
        bl = W["decode_arm_branch"](raw, 4, 0x1004, "arm")
        blx = W["decode_arm_branch"](raw, 8, 0x1008, "arm")
        self.assertEqual((b["mnemonic"], b["target"], b["target_mode"]), ("b", 0x100C, "arm"))
        self.assertEqual((bl["mnemonic"], bl["target"], bl["link"]), ("bl", 0x1004, True))
        self.assertEqual((blx["mnemonic"], blx["target_mode"]), ("blx", "thumb"))

    def test_thumb16_branch_decoder_forward_backward_and_conditional(self):
        raw = struct.pack("<HHH", 0xE002, 0xE7FD, 0xD1FE)
        forward = W["decode_arm_branch"](raw, 0, 0x2000, "thumb")
        backward = W["decode_arm_branch"](raw, 2, 0x2002, "thumb")
        conditional = W["decode_arm_branch"](raw, 4, 0x2004, "thumb")
        self.assertEqual(forward["target"], 0x2008)
        self.assertEqual(backward["target"], 0x2000)
        self.assertEqual(conditional["target"], 0x2004)
        self.assertEqual(conditional["condition"], 1)

    def test_branch_decoder_rejects_misaligned_and_unknown_mode(self):
        with self.assertRaisesRegex(ValueError, "misaligned"):
            W["decode_arm_branch"](b"\\0" * 4, 0, 0x1002, "arm")
        with self.assertRaisesRegex(ValueError, "mode must"):
            W["decode_arm_branch"](b"\\0" * 4, 0, 0x1000, "mips")

    def test_branch_scanner_requires_executable_load_range(self):
        import tempfile
        from pathlib import Path
        blob = bytearray(0x180)
        blob[:4] = bytes([0x7f]) + b"ELF"
        blob[4], blob[5] = 1, 1
        struct.pack_into("<HH", blob, 16, 3, 40)
        struct.pack_into("<I", blob, 28, 52)
        struct.pack_into("<HHHHHH", blob, 40, 52, 32, 1, 40, 0, 0)
        struct.pack_into("<IIIIIIII", blob, 52, 1, 0, 0x1000, 0, len(blob), len(blob), 5, 0x1000)
        struct.pack_into("<I", blob, 0x100, 0xEA000000)
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "fixture.so"
            p.write_bytes(blob)
            result = W["inspect_arm_branches"](
                {"file_path": str(p), "start_va": "0x1100", "size": 4, "mode": "arm"})
            self.assertEqual(result["branch_count"], 1)
            self.assertEqual(result["branches"][0]["target"], 0x1108)
            thumb_result = W["inspect_arm_branches"](
                {"file_path": str(p), "start_va": "0x1100", "size": 4, "mode": "thumb"})
            self.assertEqual(thumb_result["range"]["mode"], "thumb")


    def test_symbol_branch_recovery_handles_stripped_symbol_table(self):
        import tempfile
        from pathlib import Path
        blob = bytearray(0x180)
        blob[:4] = bytes([0x7f]) + b"ELF"
        blob[4], blob[5] = 1, 1
        struct.pack_into("<HH", blob, 16, 3, 40)
        struct.pack_into("<I", blob, 28, 52)
        struct.pack_into("<HHHHHH", blob, 40, 52, 32, 1, 40, 0, 0)
        struct.pack_into("<IIIIIIII", blob, 52, 1, 0, 0x1000, 0, len(blob), len(blob), 5, 0x1000)
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "stripped.so"
            p.write_bytes(blob)
            result = W["inspect_arm_symbol_branches"]({"file_path": str(p)})
            self.assertEqual(result["function_count"], 0)
            self.assertEqual(result["branch_count"], 0)
            self.assertEqual(result["scanned_bytes"], 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
