# Liên Quân Mobile (VN) — Static Analysis Report

- Repository: `vuangiumt00/moba_map`
- Source commit: `66213f28c7ba08a029e8fd139cbf17e68c9449cc`
- Package: `com.garena.game.kgvn`
- XAPK SHA-256 (as recorded by the extraction report): `eeb21b0e12564f915ec2a7b6ac2f8bcdf5701195c8706d14c64d2e59ae93f90e`
- Scope actually available: inventories, ELF header JSON, dynamic-symbol JSON, and first-byte signatures. The APK/XAPK and raw extracted assets are not present in this repository snapshot.

## 1. Executive summary

The package is a Unity-based Android game. The evidence is the Unity data layout (`assets/bin/Data/globalgamemanagers`, `globalgamemanagers.assets`, `level0`, `sharedassets0.assets`, `ScriptingAssemblies.json`) and UnityFS asset bundles in the asset pack.

The most valuable resource discovery is:

- `assetpack.apk:assets/game_resources.png` — 117,720,294 bytes; magic `37 7A BC AF 27 1C`, which is the 7-Zip signature. Despite its `.png` suffix, this is not a normal PNG image; it is a 7z-family archive/container.
- `assetpack.apk:assets/filelist.json.png` — 73 bytes; magic begins with JSON (`{"filelist"...`). This likely provides the file index for the packed game resources, but its full content is not included in the repository.
- `config.armeabi_v7a.apk:lib/armeabi-v7a/libResources.so` — 61,646,492 bytes and marked non-ELF by the inventory. Do not load or disassemble it as a shared library until its actual container format is identified. Earlier magic evidence recorded `37 7A BC AF`, consistent with a 7z-family container.

This means the next meaningful map/character/skill analysis must start by extracting and indexing `game_resources.png` and `libResources.so`, then parsing the Unity serialized files and AssetBundles. The current repo has only metadata about those files, not their bytes, so their contents cannot yet be inspected.

## 2. Package and inventory validation

Recorded metadata:

| Item | Recorded value |
|---|---:|
| XAPK size | 229,267,370 bytes |
| APK splits | 3 |
| DEX files | 6 |
| Native library entries | 35 |
| ELF-valid native libraries | 34 |
| Asset entries | 483 |

The native inventory currently lists all 35 native entries under `config.armeabi_v7a.apk`. It contains 34 ELF32 little-endian ARM libraries and one non-ELF entry (`libResources.so`). This is a point to re-check against the original APK splits: the report claims `analysis_scope=all_apk_splits`, but the inventory alone does not demonstrate whether every split was scanned correctly or whether native libraries exist in other splits.

The DEX inventory file and extraction log are absent from the current commit, so the count of six DEX files is metadata-only evidence here. The XAPK hash is copied from the report and has not been independently recomputed from the original XAPK in this analysis environment.

## 3. Native library triage

All listed ELF files are ELF32, little-endian, ARM (`EM_ARM`). Symbol reports expose `.dynsym`; most libraries do not expose a full debug symbol table. Export names are useful for triage, not proof of complete internal behavior.

| Library | Symbol evidence | Likely role (confidence) |
|---|---|---|
| `libxlua.so` | 643 exports; `luaL_newstate`, `luaopen_*`, `xlua_*`, `xluaL_loadbuffer` | Lua runtime with xLua bridge (high) |
| `lib_burst_generated.so` | 436 exports; Unity.Mathematics, Unity.Collections, Burst initialization, Yarp ASTC symbols | Unity Burst-generated native code and supporting texture/ASTC routines (high) |
| `libMSDKCore.so` | 1,158 exports; GCloud MSDK login/config/reporting APIs | Garena/Tencent platform SDK layer (high) |
| `libMSDKUnityAdapter.so` | 678 exports; `MSDKUnityBridge`, `SendToUnity`, Unity callbacks | MSDK-to-Unity bridge (high) |
| `libCrashSight.so` | CrashSight/UQM symbols and Unity crash callbacks | Crash reporting/diagnostics (high) |
| `libINTLVideo.so` | `intl_video_*` exports, texture/render-event functions | Video playback/recording integration (high) |
| `libPixVideoCore.so` | IJK/FFmpeg/SDL-style playback symbols | Video decode/playback core (high) |
| `libWGRecorder.so` | JNI video recorder methods and recorder lifecycle exports | Game video/audio recording integration (high) |
| `libAkDelayWG.so` | GameJoy audio recorder/plugin symbols | Audio integration/plugin (medium-high) |
| `libTDataMaster.so` | `tdm_initialize`, event/report/upload APIs | Telemetry/analytics SDK (high) |
| `libNGameNative.so` | process memory/storage helpers and background notification JNI | Android process/system utility layer (high) |
| `libRoosterNN.so` | MNN Interpreter/Session/Express/ Tensor symbols | Neural-network inference runtime; exact game feature not established (high for MNN, low for use-case) |
| `libRapidXml.so` | XML attribute/parser-style exports | XML parsing/support library (medium) |
| `libTextureCompress.so` | compression-related native library name, C++ runtime exports | Texture compression support; exact codec not established (medium-low) |
| `libmain.so` | 38 imports, one export (`JNI_OnLoad`); imports `dlopen`, `dlsym`, `mprotect`, `memmem`; globals `g_acf_array`, `g_aco_array` | Native bootstrap/loader or protection-related component is plausible, but role is unconfirmed without disassembly (low-medium) |
| `libanort.so` | 153 imports, 35 exports; includes `mmap`, `madvise`, `cacheflush`, dynamic-loader and filesystem APIs | Native runtime/system component; memory-management behavior needs disassembly before assigning a purpose (low-medium) |
| `libLocalSocket.so` | local socket connect/read/send exports | Local IPC helper (high) |
| `libBqCCS.so` | crash/logging/config callbacks | Logging/diagnostic SDK (high) |

The remaining libraries (`libMcDSP.so`, `libaovnet.so`, `libapm.so`, `libencrypt.so`, `libextractor.so`, `libgem.so`, `liblz4.so`, `libnettool.so`, `libpandora.so`, `libpixuiCurl.so`, `libqimei.so`, `libqmp.so`, `libtgpa.so`, `libtransceiver.so`, `libwukong.so`) need their full symbol summaries and/or disassembly before assigning a reliable function. Names alone are insufficient.

### Important limitation

No native library bytes are present in this repo snapshot. ELF headers and symbol lists cannot provide function bodies, call graphs, offsets, strings omitted from the symbol table, or runtime behavior. Do not treat symbol counts as a substitute for disassembly.

## 4. Unity and resource format findings

The base APK inventory contains:

- `assets/bin/Data/globalgamemanagers`
- `assets/bin/Data/globalgamemanagers.assets`
- `assets/bin/Data/level0`
- `assets/bin/Data/sharedassets0.assets`
- `assets/bin/Data/settings.xml`
- `assets/bin/Data/ScriptingAssemblies.json`
- `assets/bin/Data/RuntimeInitializeOnLoads.json`
- `assets/bin/Data/boot.config`
- `assets/bin/Data/unity default resources`
- `assets/bin/Data/Resources/unity_builtin_extra`

The asset pack includes UnityFS bundles such as:

- `assets/assetbundle/boot/allbootsres.assetbundle`
- `assets/assetbundle/preload.assetbundle`
- `assets/assetbundle/misc/splash_00_static.assetbundle`
- `assets/assetbundle/battleeffect_shilaimu.assetbundle`
- `assets/assetbundle/battleeffect_shilaimu_raw.assetbundle`
- `assets/assetbundle/modules/seasontreasure/3dui.assetbundle`

Their first bytes begin with `UnityFS`, confirming UnityFS AssetBundle containers. The version string must be read from the actual bundle header before reporting a precise Unity editor/runtime version.

Most `assets/bin/Data/<hash>` entries have opaque 32-hex-character names. The current signature report records the same small prefix pattern for many of them; this is not enough to identify their serialized Unity object types. They must be parsed with a Unity-aware asset parser and their object tables inspected.

## 5. What can and cannot be concluded about the map and skill presentation

Confirmed:

- The game uses Unity data files and UnityFS AssetBundles.
- The resource pack is stored in a file named `game_resources.png` whose magic is 7z, not PNG.
- xLua is present and exports Lua and xLua bridge APIs.
- Unity Burst-generated code is present.
- There are named battle-effect bundles, including `battleeffect_shilaimu`.

Not yet confirmed:

- Which exact AssetBundle contains the main MOBA battlefield/map.
- The map scene name, terrain meshes, minimap texture, lane/jungle geometry, or object identifiers.
- Which Lua scripts/classes drive hero skill UI, cooldown icons, targeting indicators, and battle HUD.
- Whether skill visual effects are loaded from a particular bundle or generated procedurally.
- Any class names, offsets, memory layouts, or runtime object addresses.

Do not infer these details from bundle names alone. The word `battleeffect` is a useful search hint, not proof that a bundle contains the primary map or a specific hero skill.

## 6. Required raw files for the next analysis pass

Upload the following original files (or provide a downloadable archive containing them) while preserving their bytes:

1. `assetpack.apk:assets/game_resources.png` (117,720,294 bytes).
2. `assetpack.apk:assets/filelist.json.png` (73 bytes).
3. `config.armeabi_v7a.apk:lib/armeabi-v7a/libResources.so` (61,646,492 bytes).
4. Base APK Unity data files: `globalgamemanagers`, `globalgamemanagers.assets`, `level0`, `sharedassets0.assets`, `ScriptingAssemblies.json`, `RuntimeInitializeOnLoads.json`, `settings.xml`.
5. All `.assetbundle` files from the asset pack, especially `preload.assetbundle`, `allbootsres.assetbundle`, and the named battle-effect bundles.
6. Original `libxlua.so`, `libmain.so`, `libanort.so`, and `lib_burst_generated.so` if native disassembly is required.

After those bytes are available, the next pass should:
- Identify and safely list the 7z archive members without assuming the filename extension is truthful.
- Parse the JSON file index and map entries to their archive offsets/names.
- Parse UnityFS headers and serialized Unity files; enumerate object types, names, dependencies, textures, meshes, materials, animation clips, and text assets.
- Search extracted text/config/script resources for map, minimap, hero, skill, cooldown, HUD, and battle-effect references.
- Correlate bundle dependencies and resource names before drawing a map/skill architecture.
- Disassemble only selected native libraries after confirming architecture and load addresses from the actual binaries.

## 7. Reproducibility and evidence quality

This report is based on the files committed at source commit `66213f28c7ba08a029e8fd139cbf17e68c9449cc`. It does not claim that the original XAPK, APK splits, or extracted binary resources were independently opened in this environment. All conclusions above are limited to inventory fields, recorded magic bytes, ELF headers, and exported/imported symbol names.
