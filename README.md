======================================================================
LIBRARY: /content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so
SIZE: 852736
SHA256: d466a857dab4fd5dc47f4943ee1d57bc7959403881e1f512b63d20d46379c2e0

=== ELF HEADER ===
ELF Header:
  Magic:   7f 45 4c 46 01 01 01 00 00 00 00 00 00 00 00 00 
  Class:                             ELF32
  Data:                              2's complement, little endian
  Version:                           1 (current)
  OS/ABI:                            UNIX - System V
  ABI Version:                       0
  Type:                              DYN (Shared object file)
  Machine:                           ARM
  Version:                           0x1
  Entry point address:               0x0
  Start of program headers:          52 (bytes into file)
  Start of section headers:          851816 (bytes into file)
  Flags:                             0x5000200, Version5 EABI, soft-float ABI
  Size of this header:               52 (bytes)
  Size of program headers:           32 (bytes)
  Number of program headers:         12
  Size of section headers:           40 (bytes)
  Number of section headers:         23
  Section header string table index: 22


=== DYNAMIC DEPENDENCIES ===

Dynamic section at offset 0xc6728 contains 28 entries:
  Tag        Type                         Name/Value
 0x00000003 (PLTGOT)                     0xc7a44
 0x00000002 (PLTRELSZ)                   2992 (bytes)
 0x00000017 (JMPREL)                     0x784c
 0x00000014 (PLTREL)                     REL
 0x00000011 (REL)                        0xd698
 0x00000012 (RELSZ)                      18008 (bytes)
 0x00000013 (RELENT)                     8 (bytes)
 0x6ffffffa (RELCOUNT)                   1760
 0x00000006 (SYMTAB)                     0xd2a58
 0x0000000b (SYMENT)                     16 (bytes)
 0x00000005 (STRTAB)                     0x1f0
 0x0000000a (STRSZ)                      30298 (bytes)
 0x6ffffef5 (GNU_HASH)                   0xa4fc
 0x00000004 (HASH)                       0xba74
 0x00000001 (NEEDED)                     Shared library: [libandroid.so]
 0x00000001 (NEEDED)                     Shared library: [liblog.so]
 0x00000001 (NEEDED)                     Shared library: [libm.so]
 0x00000001 (NEEDED)                     Shared library: [libdl.so]
 0x00000001 (NEEDED)                     Shared library: [libc.so]
 0x00000001 (NEEDED)                     Shared library: [libstdc++.so]
 0x00000001 (NEEDED)                     Shared library: [libanort.so]
 0x0000000e (SONAME)                     Library soname: [libextractor.so]
 0x0000001a (FINI_ARRAY)                 0xc76f0
 0x0000001c (FINI_ARRAYSZ)               8 (bytes)
 0x0000000c (INIT)                       0xccb11
 0x0000001e (FLAGS)                      BIND_NOW
 0x6ffffffb (FLAGS_1)                    Flags: NOW
 0x00000000 (NULL)                       0x0


=== DYNAMIC SYMBOLS ===

Symbol table '.dynsym' contains 846 entries:
   Num:    Value  Size Type    Bind   Vis      Ndx Name
     0: 00000000     0 NOTYPE  LOCAL  DEFAULT  UND 
     1: 00000000     0 FUNC    GLOBAL DEFAULT  UND __cxa_atexit
     2: 00000000     0 FUNC    GLOBAL DEFAULT  UND __cxa_finalize
     3: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memcpy
     4: 00000000     0 FUNC    GLOBAL DEFAULT  UND __stack_chk_fail
     5: 00000000     0 OBJECT  GLOBAL DEFAULT  UND __stack_chk_guard
     6: 00000000     0 FUNC    GLOBAL DEFAULT  UND free
     7: 00000000     0 FUNC    GLOBAL DEFAULT  UND malloc
     8: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memclr4
     9: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memmove
    10: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_mutex_destroy
    11: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_mutex_lock
    12: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_mutex_unlock
    13: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memcpy8
    14: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memcpy4
    15: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memset
    16: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memset8
    17: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_attr_destroy
    18: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_attr_init
    19: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_attr_setdetachstate
    20: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_cond_broadcast
    21: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_cond_destroy
    22: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_cond_init
    23: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_cond_wait
    24: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_create
    25: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_detach
    26: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_join
    27: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_mutex_init
    28: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_once
    29: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_setspecific
    30: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_getspecific
    31: 00000000     0 FUNC    GLOBAL DEFAULT  UND pthread_key_create
    32: 00000000     0 FUNC    GLOBAL DEFAULT  UND calloc
    33: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memmove4
    34: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memclr
    35: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memclr8
    36: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memmove8
    37: 00000000     0 FUNC    GLOBAL DEFAULT  UND strcmp
    38: 00000000     0 FUNC    GLOBAL DEFAULT  UND strlen
    39: 00000000     0 FUNC    GLOBAL DEFAULT  UND sqrt
    40: 00000000     0 FUNC    GLOBAL DEFAULT  UND AAsset_close
    41: 00000000     0 FUNC    GLOBAL DEFAULT  UND AAsset_getLength64
    42: 00000000     0 FUNC    GLOBAL DEFAULT  UND AAsset_read
    43: 00000000     0 FUNC    GLOBAL DEFAULT  UND AAsset_seek64
    44: 00000000     0 FUNC    GLOBAL DEFAULT  UND memalign
    45: 00000000     0 FUNC    GLOBAL DEFAULT  UND fprintf
    46: 00000000     0 FUNC    GLOBAL DEFAULT  UND fputs
    47: 00000000     0 OBJECT  GLOBAL DEFAULT  UND __sF
    48: 00000000     0 FUNC    GLOBAL DEFAULT  UND __errno
    49: 00000000     0 FUNC    GLOBAL DEFAULT  UND read
    50: 00000000     0 FUNC    GLOBAL DEFAULT  UND write
    51: 00000000     0 FUNC    GLOBAL DEFAULT  UND realloc
    52: 00000000     0 FUNC    GLOBAL DEFAULT  UND memcmp
    53: 00000000     0 FUNC    GLOBAL DEFAULT  UND puts
    54: 00000000     0 FUNC    GLOBAL DEFAULT  UND wcscmp
    55: 00000000     0 FUNC    GLOBAL DEFAULT  UND islower
    56: 00000000     0 FUNC    GLOBAL DEFAULT  UND isxdigit
    57: 00000000     0 FUNC    GLOBAL DEFAULT  UND vfprintf
    58: 00000000     0 FUNC    GLOBAL DEFAULT  UND fputc
    59: 00000000     0 FUNC    GLOBAL DEFAULT  UND vasprintf
    60: 00000000     0 FUNC    GLOBAL DEFAULT  UND __assert2
    61: 00000000     0 FUNC    GLOBAL DEFAULT  UND dladdr
    62: 00000000     0 FUNC    GLOBAL DEFAULT  UND fflush
    63: 00000000     0 FUNC    GLOBAL DEFAULT  UND strstr
    64: 00000000     0 FUNC    GLOBAL DEFAULT  UND towupper
    65: 00000000     0 FUNC    GLOBAL DEFAULT  UND raise
    66: 00000000     0 FUNC    GLOBAL DEFAULT  UND snprintf
    67: 00000000     0 FUNC    GLOBAL DEFAULT  UND strerror
    68: 00000000     0 FUNC    GLOBAL DEFAULT  UND chdir
    69: 00000000     0 FUNC    GLOBAL DEFAULT  UND chmod
    70: 00000000     0 FUNC    GLOBAL DEFAULT  UND close
    71: 00000000     0 FUNC    GLOBAL DEFAULT  UND fclose
    72: 00000000     0 FUNC    GLOBAL DEFAULT  UND fgets
    73: 00000000     0 FUNC    GLOBAL DEFAULT  UND fopen
    74: 00000000     0 FUNC    GLOBAL DEFAULT  UND getcwd
    75: 00000000     0 FUNC    GLOBAL DEFAULT  UND getenv
    76: 00000000     0 FUNC    GLOBAL DEFAULT  UND getpid
    77: 00000000     0 FUNC    GLOBAL DEFAULT  UND lstat
    78: 00000000     0 FUNC    GLOBAL DEFAULT  UND mkdir
    79: 00000000     0 FUNC    GLOBAL DEFAULT  UND open
    80: 00000000     0 FUNC    GLOBAL DEFAULT  UND remove
    81: 00000000     0 FUNC    GLOBAL DEFAULT  UND rename
    82: 00000000     0 FUNC    GLOBAL DEFAULT  UND rmdir
    83: 00000000     0 FUNC    GLOBAL DEFAULT  UND stat
    84: 00000000     0 FUNC    GLOBAL DEFAULT  UND symlink
    85: 00000000     0 FUNC    GLOBAL DEFAULT  UND time
    86: 00000000     0 FUNC    GLOBAL DEFAULT  UND umask
    87: 00000000     0 FUNC    GLOBAL DEFAULT  UND unlink
    88: 00000000     0 FUNC    GLOBAL DEFAULT  UND utime
    89: 00000000     0 FUNC    GLOBAL DEFAULT  UND wcscpy
    90: 00000000     0 FUNC    GLOBAL DEFAULT  UND access
    91: 00000000     0 FUNC    GLOBAL DEFAULT  UND closedir
    92: 00000000     0 FUNC    GLOBAL DEFAULT  UND opendir
    93: 00000000     0 FUNC    GLOBAL DEFAULT  UND readdir
    94: 00000000     0 FUNC    GLOBAL DEFAULT  UND ftruncate64
    95: 00000000     0 FUNC    GLOBAL DEFAULT  UND lseek64
    96: 00000000     0 FUNC    GLOBAL DEFAULT  UND readlink
    97: 00000000     0 FUNC    GLOBAL DEFAULT  UND abort
    98: 00000000     0 FUNC    GLOBAL DEFAULT  UND exit
    99: 00000000     0 FUNC    GLOBAL DEFAULT  UND printf
   100: 00000000     0 FUNC    GLOBAL DEFAULT  UND sysconf
   101: 00000000     0 FUNC    GLOBAL DEFAULT  UND gettimeofday
   102: 00000000     0 FUNC    GLOBAL DEFAULT  UND gmtime
   103: 00000000     0 FUNC    GLOBAL DEFAULT  UND localtime
   104: 00000000     0 FUNC    GLOBAL DEFAULT  UND mktime
   105: 00000000     0 FUNC    GLOBAL DEFAULT  UND AAssetManager_fromJava
   106: 00000000     0 FUNC    GLOBAL DEFAULT  UND AAssetManager_open
   107: 00000000     0 FUNC    GLOBAL DEFAULT  UND __aeabi_memset4
   108: 00000000     0 FUNC    GLOBAL DEFAULT  UND __android_log_print
   109: 00000000     0 FUNC    GLOBAL DEFAULT  UND __gnu_Unwind_Find_exidx
   110: 000c6454     8 OBJECT  GLOBAL DEFAULT   17 _ZTIf
   111: 0009f9c1    16 FUNC    GLOBAL DEFAULT   13 _ZNSt8bad_castC2Ev
   112: 0008c6e1  1528 FUNC    GLOBAL DEFAULT   13 _ZN3oo231newLZ_put_excesses_u32_separateEPhS0_PKji
   113: 000873e9    16 FUNC    GLOBAL DEFAULT   13 _ZN3oo223newlz_tans_Encoder_SizeEi
   114: 000c64cc     8 OBJECT  GLOBAL DEFAULT   17 _ZTIg
   115: 0007985d   224 FUNC    WEAK   DEFAULT   13 _ZN3oo217rrScopeArenaAlloc5AllocEiPNS_16rrArenaAllocatorE
   116: 000940f5   100 FUNC    GLOBAL DEFAULT   13 _ZN3oo228rrPutVariableModPow2SeriesWBEPhjii
   117: 000c624c     8 OBJECT  GLOBAL DEFAULT   17 _ZTIh
   118: 000c62ec     8 OBJECT  GLOBAL DEFAULT   17 _ZTIi
   119: 00043281   124 FUNC    GLOBAL DEFAULT   13 OodleLZ_CheckSeekTableCRCs
   120: 00044f15     4 FUNC    GLOBAL DEFAULT   13 _ZN3oo218MemsetQuantum_TestEPKhi
   121: 000c6314     8 OBJECT  GLOBAL DEFAULT   17 _ZTIj
   122: 000930cd    20 FUNC    GLOBAL DEFAULT   13 Oodle_SetUsageWarnings
   123: 0009dc15    16 FUNC    GLOBAL DEFAULT   13 _ZN3oo213rrLog_DisableEv
   124: 000c633c     8 OBJECT  GLOBAL DEFAULT   17 _ZTIl
   125: 0009333d   134 FUNC    GLOBAL DEFAULT   13 _ZN3oo219rrBigHash64_CombineEyy
   126: 000c6364     8 OBJECT  GLOBAL DEFAULT   17 _ZTIm
   127: 0009f999    16 FUNC    GLOBAL DEFAULT   13 _ZNSt20bad_array_new_lengthC2Ev
   128: 00082975   424 FUNC    GLOBAL DEFAULT   13 _ZN3oo235newLZ_decode_alphabet_shape_runlensEPtjjPKhPNS_11_rrVarBits_E
   129: 000c63dc     8 OBJECT  GLOBAL DEFAULT   17 _ZTIn
   130: 00094f79    84 FUNC    GLOBAL DEFAULT   13 _ZN3oo214rrCountNumSameEPKvS1_i
   131: 0009dbe1    28 FUNC    GLOBAL DEFAULT   13 _ZN3oo210rrvsprintfEPcPKcSt9__va_list
   132: 0009e141    52 FUNC    GLOBAL DEFAULT   13 __cxa_get_globals_fast
   133: 000c6404     8 OBJECT  GLOBAL DEFAULT   17 _ZTIo
   134: 000c629c     8 OBJECT  GLOBAL DEFAULT   17 _ZTIs
   135: 000905e9   132 FUNC    GLOBAL DEFAULT   13 _ZN3oo216LRMSet_FindMatchEPKNS_6LRMSetEjPKhS4_Pii
   136: 000c62c4     8 OBJECT  GLOBAL DEFAULT   17 _ZTIt
   137: 0004d831   312 FUNC    WEAK   DEFAULT   13 _ZN3oo223newlz_vtable_setup_ctmfINS_8FastCTMFItEEEEvPNS_12newlz_vtableEPKhS6_iPNS_16rrArenaAllocatorEi
   138: 00052f95    52 FUNC    WEAK   DEFAULT   13 _ZN3oo212void_deletorINS_4CTMFIjLi1ELi0ELi4EEEEEvPv
   139: 00090fcd   216 FUNC    GLOBAL DEFAULT   13 _ZN3oo215LRMScanner_InitEPNS_10LRMScannerEPKNS_6LRMSetEPKhS6_i
   140: 000c6184     8 OBJECT  GLOBAL DEFAULT   17 _ZTIv
   141: 000927f1    12 FUNC    GLOBAL DEFAULT   13 _ZN3oo241entropysets_order0_codelen_bits_cpudetectEv
   142: 000c61fc     8 OBJECT  GLOBAL DEFAULT   17 _ZTIw
   143: 000c638c     8 OBJECT  GLOBAL DEFAULT   17 _ZTIx
   144: 000453a9   200 FUNC    GLOBAL DEFAULT   13 _ZN3oo234OodleLZB_CompressFast_ResetContextEPNS_29OodleLZB_CompressFast_ContextEPvii
   145: 000c63b4     8 OBJECT  GLOBAL DEFAULT   17 _ZTIy
   146: 00060175   276 FUNC    WEAK   DEFAULT   13 _ZN3oo24CTMFIjLi0ELi0ELi4EE8allocateEiiiPNS_16rrArenaAllocatorEi
   147: 00042c79   108 FUNC    GLOBAL DEFAULT   13 OodleLZ_MakeSeekChunkLen
   148: 00044379    92 FUNC    GLOBAL DEFAULT   13 _ZN3oo224Oodle_Core_Malloc_FailedEi
   149: 0009da35   132 FUNC    GLOBAL DEFAULT   13 _ZN3oo211rrvsnprintfEPciPKcSt9__va_list
   150: 00055c55   332 FUNC    WEAK   DEFAULT   13 _ZN3oo223newlz_vtable_setup_ctmfINS_4CTMFIjLi0ELi0ELi4EEEEEvPNS_12newlz_vtableEPKhS6_iPNS_16rrArenaAllocatorEi
   151: 00090a2d   204 FUNC    GLOBAL DEFAULT   13 _ZN3oo217LRM_CreateCascadeEPKhiiiiii
   152: 000980bb     8 FUNC    GLOBAL DEFAULT   13 _ZN3oo220rrHuffman_GetCodeLenEPKNS_9rrHuffmanEi
   153: 000c2948    12 OBJECT  GLOBAL DEFAULT   16 _ZTSSt8bad_cast
   154: 000963e9   458 FUNC    GLOBAL DEFAULT   13 _ZN3oo231rrHuffman_BuildCodeLens_BranchyEPNS_9rrHuffmanEiPNS_22rrHuffman_CharAndCountE
   155: 0008e221  3532 FUNC    GLOBAL DEFAULT   13 _ZN3oo233newLZ_put_offset_44_or_alt_arraysEPhS0_S0_PjijfPKNS_13OodleSpeedFitEPffNS_16ENewLZ_MinOffsetEiPiPNS_16rrArenaAllocatorENS_24OodleLZ_CompressionLevelES1_S1_
   156: 00091de5   808 FUNC    GLOBAL DEFAULT   13 _ZN3oo217CountHistoArrayU8EPKhiPjib
   157: 0009a961    12 FUNC    GLOBAL DEFAULT   13 _ZN3oo220speedfit_get_defaultEv
   158: 0004d2dd   312 FUNC    WEAK   DEFAULT   13 _ZN3oo223newlz_vtable_setup_ctmfINS_8FastCTMFIjEEEEvPNS_12newlz_vtableEPKhS6_iPNS_16rrArenaAllocatorEi
   159: 00079d8d   276 FUNC    WEAK   DEFAULT   13 _ZN3oo24CTMFItLi1ELi0ELi4EE8allocateEiiiPNS_16rrArenaAllocatorEi
   160: 000931d9    20 FUNC    GLOBAL DEFAULT   13 OodleCore_Plugins_SetPrintf
   161: 0009f969     4 FUNC    GLOBAL DEFAULT   13 _ZNSt13bad_exceptionD0Ev
   162: 000947a3   144 FUNC    GLOBAL DEFAULT   13 _ZN3oo229rrGetVariableModPow2SeriesWBAEPKhS1_Piii
   163: 0006491d  3888 FUNC    GLOBAL DEFAULT   13 _ZN3oo223newLZF_decode_parse_rawEPhiS0_S0_PKhPNS_19newLZF_chunk_arraysEPi
   164: 00094345   286 FUNC    GLOBAL DEFAULT   13 _ZN3oo230rrPut64VariableModPow2SeriesWBEPhyii
   165: 0009e759   364 FUNC    GLOBAL DEFAULT   13 __cxa_call_unexpected
   166: 00067be9 20428 FUNC    GLOBAL DEFAULT   13 _ZN3oo227newLZF_encode_chunk_optimalEPKNS_12newlz_vtableEPNS_21newlz_encoder_scratchEPKhS6_iPhS7_iPiPfPKNS_25OodleKrakenChunkDeadlinesE
   167: 000c80fc     4 OBJECT  GLOBAL DEFAULT   22 _ZN3oo228g_fp_OodleCore_Plugin_PrintfE
   168: 0008fd55    78 FUNC    GLOBAL DEFAULT   13 _ZN3oo215LRM_FillSeveralEPPNS_3LRMEPKhS4_iiii
   169: 000c66e4    20 OBJECT  GLOBAL DEFAULT   17 _ZTVSt9exception
   170: 00043475    32 FUNC    GLOBAL DEFAULT   13 OodleLZ_CompressionLevel_GetName
   171: 00089eb1  1472 FUNC    GLOBAL DEFAULT   13 _ZN3oo221newlz_compress_vtableEPNS_12newlz_vtableEPKhPhiS3_PKNS_10LRMCascadeEPNS_16rrArenaAllocatorE
   172: 000c65b0    28 OBJECT  GLOBAL DEFAULT   17 _ZTVN10__cxxabiv116__enum_type_infoE
   173: 00052c5d    36 FUNC    WEAK   DEFAULT   13 _ZN3oo215void_destructorINS_8FastCTMFItEEEEvPv
   174: 0008ccd9  4862 FUNC    GLOBAL DEFAULT   13 _ZN3oo226newLZ_put_offsets_excessesEPhS0_PKhPKjiiS4_iii
   175: 0009b5a1  7540 FUNC    GLOBAL DEFAULT   13 _ZN3oo212rrvsprintfcbEPFPcS0_PviES1_S0_PKcSt9__va_list
   176: 00097aa5   212 FUNC    GLOBAL DEFAULT   13 _ZN3oo216rrHuffman_CreateEiiPv
   177: 0004c20d     4 FUNC    GLOBAL DEFAULT   13 _ZN3oo217rrlog2_U64_approxEy
   178: 000c2903    18 OBJECT  GLOBAL DEFAULT   16 _ZTSSt13bad_exception
   179: 000c6668    28 OBJECT  GLOBAL DEFAULT   17 _ZTVN10__cxxabiv117__pbase_type_infoE
   180: 00090e65   106 FUNC    GLOBAL DEFAULT   13 _ZN3oo235LRM_CascadeGetSet_UpdateIncrementalEPNS_10LRMCascadeEPNS_6LRMSetEPKh
   181: 0007bca5   252 FUNC    GLOBAL DEFAULT   13 _ZN3oo219simd_interleave_8x2EPtiPKhS2_
   182: 000c80c4    24 OBJECT  GLOBAL DEFAULT   22 _ZN3oo224newlz_literals_type_nameE
   183: 00080181  3092 FUNC    GLOBAL DEFAULT   13 _ZN3oo220newlz_get_array_tansEPKhiPhiS2_S2_
   184: 0003e7a0   180 FUNC    GLOBAL DEFAULT   13 JNI_OnLoad
   185: 000521ed    36 FUNC    WEAK   DEFAULT   13 _ZN3oo215void_destructorINS_8FastCTMFIjEEEEvPv
   186: 00045221   108 FUNC    GLOBAL DEFAULT   13 _ZN3oo234OodleLZB_CompressFast_AllocContextEiiPh
   187: 00092501    16 FUNC    GLOBAL DEFAULT   13 _ZN3oo225entropysets_cross_codelenERKNS_8Histo256EjRKNS_27entropyset_codelens_U16_256E
   188: 00044d09   142 FUNC    GLOBAL DEFAULT   13 _ZN3oo224LZLargeQuantumHeader_PutEPhPKNS_15LZQuantumHeaderEii
   189: 00095f01   240 FUNC    GLOBAL DEFAULT   13 _ZN3oo218EntropyOfDeltaRiceEPiiii
   190: 0003e254   176 FUNC    GLOBAL DEFAULT   13 ExtractInit
   191: 000c83a0     4 OBJECT  GLOBAL DEFAULT BAD[0x17] _ZN3oo222fp_ThreadProfiler_PushE
   192: 0004c305    18 FUNC    GLOBAL DEFAULT   13 _ZN3oo211rr_isnaninfEd
   193: 0004c38b    44 FUNC    GLOBAL DEFAULT   13 _ZN3oo213rrClosestPow2Ej
   194: 00043217   106 FUNC    GLOBAL DEFAULT   13 OodleLZ_GetSeekEntryPackedPos
   195: 00052245   272 FUNC    WEAK   DEFAULT   13 _ZN3oo28FastCTMFIjE8allocateEiiiPNS_16rrArenaAllocatorEi
   196: 00087437    36 FUNC    GLOBAL DEFAULT   13 _ZN3oo223newlz_tans_Decoder_InitEPvii
   197: 000c656c    28 OBJECT  GLOBAL DEFAULT   17 _ZTVN10__cxxabiv117__array_type_infoE
   198: 0008fe11   120 FUNC    GLOBAL DEFAULT   13 _ZN3oo211LRM_DestroyEPNS_3LRME
   199: 0009f9ad    12 FUNC    GLOBAL DEFAULT   13 _ZNKSt20bad_array_new_length4whatEv
   200: 00052211    52 FUNC    WEAK   DEFAULT   13 _ZN3oo212void_deletorINS_8FastCTMFIjEEEEvPv
   201: 00092511    26 FUNC    GLOBAL DEFAULT   13 _ZN3oo234entropysets_codelen_of_small_arrayEPKhiRKNS_27entropyset_codelens_U16_256E
   202: 000c8404     4 OBJECT  GLOBAL DEFAULT BAD[0x17] __cxa_new_handler
   203: 0008fe89   658 FUNC    GLOBAL DEFAULT   13 _ZN3oo213LRM_FindMatchEPKNS_3LRMEjPKhS4_Pii
   204: 0008bcf1  1112 FUNC    GLOBAL DEFAULT   13 _ZN3oo218newLZ_get_excessesEPNS_11_rrVarBits_ES1_PjS2_i
   205: 00097d05   484 FUNC    GLOBAL DEFAULT   13 _ZN3oo226rrHuffman_BuildDecodeTableEPNS_9rrHuffmanE
   206: 0009e0f9    72 FUNC    GLOBAL DEFAULT   13 __cxa_get_globals
   207: 0009dcc5    92 FUNC    GLOBAL DEFAULT   13 __cxa_throw
   208: 000c6634    40 OBJECT  GLOBAL DEFAULT   17 _ZTVN10__cxxabiv121__vmi_class_type_infoE
   209: 000c615c    28 OBJECT  GLOBAL DEFAULT   17 _ZTVN10__cxxabiv123__fundamental_type_infoE
   210: 0008ba35     4 FUNC    GLOBAL DEFAULT   13 _ZN3oo228newLZ_offsetalt_decode_arm64EPNS_17KrakenOffsetStateE
   211: 00079c61   210 FUNC    WEAK   DEFAULT   13 _ZN3oo24CTMFItLi0ELi0ELi4EE15step_and_insertEPKhi
   212: 0009fa05    16 FUNC    GLOBAL DEFAULT   13 _ZNSt10bad_typeidD0Ev
   213: 000c2817     4 OBJECT  GLOBAL DEFAULT   16 _ZTSPDh
   214: 000c83f0     1 OBJECT  GLOBAL DEFAULT BAD[0x17] _ZN3oo229g_Oodle_UsageWarningsDisabledE
   215: 00082059   216 FUNC    GLOBAL DEFAULT   13 _ZN3oo224newLZ_decode_unary_blockEPhiPNS_14BlockBitReaderE
   216: 000887cd  3528 FUNC    GLOBAL DEFAULT   13 _ZN3oo221newlz_tans_PackCountsEPNS_11_rrVarBits_EiPKjii
   217: 000c285f     4 OBJECT  GLOBAL DEFAULT   16 _ZTSPDi
   218: 00043c3d   212 FUNC    GLOBAL DEFAULT   13 OodleLZ_GetCompressScratchMemBound
   219: 0004481d    38 FUNC    GLOBAL DEFAULT   13 _ZN3oo236rrLZH_ComputeHuffmanTransmissionCostEPKjiPNS_16rrArenaAllocatorEPKNS_23OodleLZ_CompressOptionsE
   220: 000c6700    20 OBJECT  GLOBAL DEFAULT   17 _ZTVSt13bad_exception
   221: 0009f957     2 FUNC    GLOBAL DEFAULT   13 _ZNSt13bad_exceptionD1Ev
   222: 000915c5   260 FUNC    GLOBAL DEFAULT   13 _ZN3oo229LRMSet_CheckWholeMatchQuantumEPKNS_6LRMSetEPKhii
   223: 000c2784     4 OBJECT  GLOBAL DEFAULT   16 _ZTSPDn
   224: 000c281b     5 OBJECT  GLOBAL DEFAULT   16 _ZTSPKDh
   225: 0004c3d5    24 FUNC    GLOBAL DEFAULT   13 _ZN3oo212rrPrevPow2_AEj
   226: 000c2863     5 OBJECT  GLOBAL DEFAULT   16 _ZTSPKDi
   227: 00093111   108 FUNC    GLOBAL DEFAULT   13 OodleCore_Plugin_Printf_Default
   228: 0004096f    44 FUNC    GLOBAL DEFAULT   13 OodleLZ_ThreadPhased_BlockDecoderMemorySizeNeeded
   229: 00043c15    40 FUNC    GLOBAL DEFAULT   13 _ZN3oo255OodleLZ_CompressOptions_GetDefault_Or_Copy_And_ValidateEPKNS_23OodleLZ_CompressOptionsEPS0_
   230: 0008f1f5   106 FUNC    GLOBAL DEFAULT   13 _ZN3oo215LRM_InitialHashEPKhi
   231: 000c2853     4 OBJECT  GLOBAL DEFAULT   16 _ZTSPDs
   232: 0008ba41   688 FUNC    GLOBAL DEFAULT   13 _ZN3oo227newLZ_offsetalt_decode_neonEPNS_17KrakenOffsetStateE
   233: 000c2847     4 OBJECT  GLOBAL DEFAULT   16 _ZTSPDu
   234: 000c2788     5 OBJECT  GLOBAL DEFAULT   16 _ZTSPKDn
   235: 0007c445   228 FUNC    GLOBAL DEFAULT   13 _ZN3oo233newlz_array_estimate_complen_bitsEPKjij
   236: 0007993d    36 FUNC    WEAK   DEFAULT   13 _ZN3oo215void_destructorINS_4CTMFItLi0ELi0ELi4EEEEEvPv
   237: 000c6178    12 OBJECT  GLOBAL DEFAULT   17 _ZTIN10__cxxabiv123__fundamental_type_infoE
   238: 000c65d8    40 OBJECT  GLOBAL DEFAULT   17 _ZTVN10__cxxabiv117__class_type_infoE
   239: 00092255   136 FUNC    GLOBAL DEFAULT   13 _ZN3oo221rrEntropyOfHistogramTEPKjij
   240: 0009b531    10 FUNC    GLOBAL DEFAULT   13 _ZN3oo227histo_estimate_complen_bitsERKNS_8Histo256Ei
   241: 000c2857     5 OBJECT  GLOBAL DEFAULT   16 _ZTSPKDs
   242: 000514bd   148 FUNC    GLOBAL DEFAULT   13 _ZN3oo215Kraken_CompressENS_18OodleLZ_CompressorEPKhPhiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsES2_PKNS_10LRMCascadeEPNS_16rrArenaAllocatorE
   243: 000c284b     5 OBJECT  GLOBAL DEFAULT   16 _ZTSPKDu
   244: 00094463   372 FUNC    GLOBAL DEFAULT   13 _ZN3oo230rrGet64VariableModPow2SeriesWBEPKhS1_Pyii
   245: 0008f263     4 FUNC    GLOBAL DEFAULT   13 _ZN3oo217LRM_GetHashMulEndEPKNS_3LRME
   246: 0009252d   220 FUNC    GLOBAL DEFAULT   13 _ZN3oo228entropysets_codelen_of_arrayEPKhiRKNS_8Histo256Ei
   247: 0004412d    12 FUNC    GLOBAL DEFAULT   13 OodleLZ_CompressOptions_GetDefault
   248: 0009dcbf     4 FUNC    GLOBAL DEFAULT   13 __cxa_free_dependent_exception
   249: 000c83ec     4 OBJECT  GLOBAL DEFAULT BAD[0x17] _ZN3oo224g_Oodle_Debug_TweakValueE
   250: 0006cd61   932 FUNC    GLOBAL DEFAULT   13 _ZN3oo218Mermaid_FillVTableEPNS_12newlz_vtableENS_18OodleLZ_CompressorEiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsEPKhS8_PNS_16rrArenaAllocatorE
   251: 000c83ac    56 OBJECT  GLOBAL DEFAULT BAD[0x17] _ZN3oo221g_OodleLZLegacyVTableE
   252: 0009a675    88 FUNC    GLOBAL DEFAULT   13 _ZN3oo223rrPrintStringWithLengthEPKci
   253: 000c611c    12 OBJECT  GLOBAL DEFAULT   17 _ZTIN10__cxxabiv119__pointer_type_infoE
   254: 0009b53b    80 FUNC    GLOBAL DEFAULT   13 _ZN3oo216histo_estimate_JERKNS_8Histo256EifPKNS_13OodleSpeedFitE
   255: 00097ee9   466 FUNC    GLOBAL DEFAULT   13 _ZN3oo230rrHuffman_BuildFastDecodeTableEPNS_9rrHuffmanEi
   256: 000c6600    40 OBJECT  GLOBAL DEFAULT   17 _ZTVN10__cxxabiv120__si_class_type_infoE
   257: 0009473f   100 FUNC    GLOBAL DEFAULT   13 _ZN3oo229rrPutVariableModPow2SeriesWBAEPhiii
   258: 000836d5   232 FUNC    GLOBAL DEFAULT   13 _ZN3oo221newLZ_get_array_splitEPKhiPhiS2_S2_
   259: 00094663   220 FUNC    GLOBAL DEFAULT   13 _ZN3oo229rrGetVariableModPow2_FileSizeEPKhS1_Px
   260: 000c6134    12 OBJECT  GLOBAL DEFAULT   17 _ZTIN10__cxxabiv129__pointer_to_member_type_infoE
   261: 0004c355    30 FUNC    GLOBAL DEFAULT   13 _ZN3oo210rrNextPow2Ej
   262: 00099f81   804 FUNC    GLOBAL DEFAULT   13 _ZN3oo220rrPrintfArrayGenericEPKviiiPKciS3_S3_
   263: 000924b5    76 FUNC    GLOBAL DEFAULT   13 _ZN3oo229entropysets_histo_to_codelensERKNS_8Histo256EiPNS_27entropyset_codelens_U16_256E
   264: 00085ac1   292 FUNC    GLOBAL DEFAULT   13 _ZN3oo228newLZ_put_multiarray_indexedEPhS0_PKPKhPKiijfPKNS_13OodleSpeedFitEPfPNS_16rrArenaAllocatorEi
   265: 000827ad   456 FUNC    GLOBAL DEFAULT   13 _ZN3oo242newLZ_decode_alphabet_shape_run_pairs_neonEPtPNS_14BlockBitReaderEPKhj
   266: 000530dd   452 FUNC    WEAK   DEFAULT   13 _ZN3oo24CTMFIjLi1ELi0ELi4EE20set_base_and_preloadEPKvS3_i
   267: 00089de5    56 FUNC    GLOBAL DEFAULT   13 _ZN3oo212newlz_vtableD1Ev
   268: 0007a1bd   140 FUNC    WEAK   DEFAULT   13 _ZN3oo212void_deletorINS_5CTMF2ItLi4ELi0ELi4EEEEEvPv
   269: 0007cc31   346 FUNC    GLOBAL DEFAULT   13 _ZN3oo222newLZ_put_array_memsetEPhS0_PKhijfPKNS_13OodleSpeedFitEPfPNS_16rrArenaAllocatorE
   270: 00097b79   372 FUNC    GLOBAL DEFAULT   13 _ZN3oo220rrHuffman_CreateCopyEPKNS_9rrHuffmanEPv
   271: 0006011d    36 FUNC    WEAK   DEFAULT   13 _ZN3oo215void_destructorINS_4CTMFIjLi0ELi0ELi4EEEEEvPv
   272: 0009dd4b     4 FUNC    GLOBAL DEFAULT   13 __cxa_get_exception_ptr
   273: 000906a1    88 FUNC    GLOBAL DEFAULT   13 _ZN3oo216LRM_AllocCascadeEv
   274: 0009fa01     4 FUNC    GLOBAL DEFAULT   13 _ZNSt10bad_typeidD1Ev
   275: 000b94f4    32 OBJECT  GLOBAL DEFAULT   16 _ZN3oo225c_overlap_offset_step1addE
   276: 000c6140    28 OBJECT  GLOBAL DEFAULT   17 _ZTVN10__cxxabiv116__shim_type_infoE
   277: 000931ed    20 FUNC    GLOBAL DEFAULT   13 OodleCore_Plugins_SetAssertion
   278: 00089e1d   148 FUNC    GLOBAL DEFAULT   13 _ZN3oo219newlz_enc_mem_boundEPNS_12newlz_vtableEi
   279: 0009f957     2 FUNC    GLOBAL DEFAULT   13 _ZNSt13bad_exceptionD2Ev
   280: 00087407    48 FUNC    GLOBAL DEFAULT   13 _ZN3oo223newlz_tans_Encoder_InitEPvii
   281: 0009ea79    16 FUNC    GLOBAL DEFAULT   13 __cxa_deleted_virtual
   282: 0004c2e1    20 FUNC    GLOBAL DEFAULT   13 _ZN3oo213rrIlog2roundfEf
   283: 00089dc5    32 FUNC    GLOBAL DEFAULT   13 _ZN3oo212newlz_vtableC1Ev
   284: 00079995   276 FUNC    WEAK   DEFAULT   13 _ZN3oo24CTMFItLi0ELi0ELi4EE8allocateEiiiPNS_16rrArenaAllocatorEi
   285: 0008ac1d  1188 FUNC    GLOBAL DEFAULT   13 _ZN3oo227newLZ_offset44_decode64_tabEPNS_17KrakenOffsetStateE
   286: 0009a485   496 FUNC    GLOBAL DEFAULT   13 _ZN3oo216rrPrintfF32ArrayEPKfiPKciii
   287: 00079961    52 FUNC    WEAK   DEFAULT   13 _ZN3oo212void_deletorINS_4CTMFItLi0ELi0ELi4EEEEEvPv
   288: 0009f9f1    16 FUNC    GLOBAL DEFAULT   13 _ZNSt10bad_typeidC1Ev
   289: 00072a01   332 FUNC    WEAK   DEFAULT   13 _ZN3oo223newlz_vtable_setup_ctmfINS_4CTMFItLi1ELi0ELi4EEEEEvPNS_12newlz_vtableEPKhS6_iPNS_16rrArenaAllocatorEi
   290: 00095e51   176 FUNC    GLOBAL DEFAULT   13 _ZN3oo219EntropyOfCountsRiceEPiii
   291: 0009e1c5    20 FUNC    GLOBAL DEFAULT   13 _ZSt14get_unexpectedv
   292: 000c66f8     8 OBJECT  GLOBAL DEFAULT   17 _ZTISt9exception
   293: 00038380     4 FUNC    GLOBAL DEFAULT   13 _Znwj
   294: 0004424d   300 FUNC    GLOBAL DEFAULT   13 OodleKraken_Decode_Headerless
   295: 000c65cc    12 OBJECT  GLOBAL DEFAULT   17 _ZTIN10__cxxabiv116__enum_type_infoE
   296: 0009e035   120 FUNC    GLOBAL DEFAULT   13 __cxa_rethrow_primary_exception
   297: 0009e28d    36 FUNC    GLOBAL DEFAULT   13 _ZSt15set_new_handlerPFvvE
   298: 0007a8e5   140 FUNC    GLOBAL DEFAULT   13 _ZN3oo223simd_horizontal_sum_s32EPKii
   299: 000976dd   152 FUNC    GLOBAL DEFAULT   13 _ZN3oo226rrHuffman_BuildEncodeTableEPNS_9rrHuffmanE
   300: 000451ef    50 FUNC    GLOBAL DEFAULT   13 _ZN3oo234OodleLZB_CompressFast_ResetContextEPNS_29OodleLZB_CompressFast_ContextE
   301: 00044771   172 FUNC    WEAK   DEFAULT   13 _ZN3oo217rrScopeArenaAllocC2EiPNS_16rrArenaAllocatorEPPv
   302: 000c811c     0 NOTYPE  GLOBAL DEFAULT  ABS _edata
   303: 000c28f6    13 OBJECT  GLOBAL DEFAULT   16 _ZTSSt9exception
   304: 00092e

=== IMPORTED SYMBOLS ===
         U 
         U AAsset_close
         U AAsset_getLength64
         U AAssetManager_fromJava
         U AAssetManager_open
         U AAsset_read
         U AAsset_seek64
         U abort
         U access
         U __aeabi_memclr
         U __aeabi_memclr4
         U __aeabi_memclr8
         U __aeabi_memcpy
         U __aeabi_memcpy4
         U __aeabi_memcpy8
         U __aeabi_memmove
         U __aeabi_memmove4
         U __aeabi_memmove8
         U __aeabi_memset
         U __aeabi_memset4
         U __aeabi_memset8
         U __android_log_print
         U __assert2
         U calloc
         U chdir
         U chmod
         U close
         U closedir
         U __cxa_atexit
         U __cxa_atexit
         U __cxa_finalize
         U __cxa_finalize
         U dladdr
         U __errno
         U __errno
         U exit
         U fclose
         U fflush
         U fgets
         U fopen
         U fprintf
         U fputc
         U fputs
         U free
         U ftruncate64
         U g_acf_array
         U g_aco_array
         U getcwd
         U getenv
         U getpagesize
         U getpid
         U gettimeofday
         U gmtime
         U __gnu_Unwind_Find_exidx
         U islower
         U isxdigit
         U localtime
         U lseek64
         U lstat
         U malloc
         U memalign
         U memcmp
         U memcmp
         U mkdir
         U mktime
         U mprotect
         U open
         U opendir
         U printf
         U pthread_attr_destroy
         U pthread_attr_init
         U pthread_attr_setdetachstate
         U pthread_cond_broadcast
         U pthread_cond_destroy
         U pthread_cond_init
         U pthread_cond_wait
         U pthread_create
         U pthread_detach
         U pthread_getspecific
         U pthread_join
         U pthread_key_create
         U pthread_mutex_destroy
         U pthread_mutex_init
         U pthread_mutex_lock
         U pthread_mutex_unlock
         U pthread_once
         U pthread_setspecific
         U puts
         U raise
         U read
         U readdir
         U readlink
         U realloc
         U remove
         U rename
         U rmdir
         U __sF
         U snprintf
         U sqrt
         U __stack_chk_fail
         U __stack_chk_fail
         U __stack_chk_guard
         U __stack_chk_guard
         U stat
         U strcmp
         U strerror
         U strlen
         U strlen
         U strncmp
         U strstr
         U symlink
         U sysconf
         U time
         U towupper
         U umask
         U unlink
         U utime
         U vasprintf
         U vfprintf
         U __vsnprintf_chk
         U wcscmp
         U wcscpy
         U write
         w xxxxXXXXxxxx


=== EXPORTED SYMBOLS ===
000c811c A __bss_start
0009dca3 T __cxa_allocate_dependent_exception
0009dc69 T __cxa_allocate_exception
0009ddfd T __cxa_begin_catch
0009dd51 T __cxa_begin_cleanup
0009e759 T __cxa_call_unexpected
0009df25 T __cxa_current_exception_type
0009dfd5 T __cxa_current_primary_exception
0009dee5 T __cxa_decrement_exception_refcount
0009ea79 T __cxa_deleted_virtual
0009fbd9 T __cxa_demangle
0009de6d T __cxa_end_catch
0009dc25 T __cxa_end_cleanup
0009dcbf T __cxa_free_dependent_exception
0009dc93 T __cxa_free_exception
0009dd4b T __cxa_get_exception_ptr
0009e0f9 T __cxa_get_globals
0009e141 T __cxa_get_globals_fast
0009dfb9 T __cxa_increment_exception_refcount
000c8404 A __cxa_new_handler
0009ea69 T __cxa_pure_virtual
0009df5d T __cxa_rethrow
0009e035 T __cxa_rethrow_primary_exception
000c8110 A __cxa_terminate_handler
0009dcc5 T __cxa_throw
0009e0d1 T __cxa_uncaught_exception
0009e0e1 T __cxa_uncaught_exceptions
000c8114 A __cxa_unexpected_handler
0009f351 T __dynamic_cast
000c811c A _edata
000ca628 A _end
0003e37c T ExtractFile
0003e38c T ExtractFile2
0003e254 T ExtractInit
0003e304 T ExtractUnInit
0009e2c5 T __gxx_personality_v0
0003e7a0 T JNI_OnLoad
0009317d T OodleCore_Plugin_DisplayAssertion_Default
0009310b T OodleCore_Plugin_Free_Default
00093101 T OodleCore_Plugin_MallocAligned_Default
00093111 T OodleCore_Plugin_Printf_Default
000932d5 T OodleCore_Plugin_Printf_Verbose
000931a9 T OodleCore_Plugin_RunJob_Default
000931bd T OodleCore_Plugins_SetAllocators
000931ed T OodleCore_Plugins_SetAssertion
00093201 T OodleCore_Plugins_SetJobSystem
0009324d T OodleCore_Plugins_SetJobSystemAndCount
000931d9 T OodleCore_Plugins_SetPrintf
000931b9 T OodleCore_Plugin_WaitJob_Default
00093005 T Oodle_GetConfigValues
0004424d T OodleKraken_Decode_Headerless
00043281 T OodleLZ_CheckSeekTableCRCs
000434b1 T OodleLZ_Compress
00043475 T OodleLZ_CompressionLevel_GetName
0004412d T OodleLZ_CompressOptions_GetDefault
00044139 T OodleLZ_CompressOptions_Validate
00041ac9 T OodleLZ_Compressor_GetName
00042d55 T OodleLZ_CreateSeekTable
00040af1 T OodleLZDecoder_Create
00040d05 T OodleLZDecoder_DecodeSome
00040ced T OodleLZDecoder_Destroy
00043f75 T OodleLZDecoder_MakeValidCircularWindowSize
0004099d T OodleLZDecoder_MemorySizeNeeded
00040c01 T OodleLZDecoder_Reset
00041af1 T OodleLZ_Decompress
00042ea5 T OodleLZ_FillSeekTable
00043209 T OodleLZ_FindSeekEntry
000431f9 T OodleLZ_FreeSeekTable
000421f1 T OodleLZ_GetAllChunksCompressor
00042479 T OodleLZ_GetChunkCompressor
00042a4d T OodleLZ_GetCompressedBufferSizeNeeded
00042505 T OodleLZ_GetCompressedStepForRawStep
00043c3d T OodleLZ_GetCompressScratchMemBound
000429a9 T OodleLZ_GetDecodeBufferSize
000423ed T OodleLZ_GetFirstChunkCompressor
000429c7 T OodleLZ_GetInPlaceDecodeBufferSize
00042ce5 T OodleLZ_GetNumSeekChunks
00043217 T OodleLZ_GetSeekEntryPackedPos
00042d43 T OodleLZ_GetSeekTableMemorySizeNeeded
00043495 T OodleLZ_Jobify_GetName
0004c131 T OodleLZLegacyVTable_InstallToCore
00042c79 T OodleLZ_MakeSeekChunkLen
0004096f T OodleLZ_ThreadPhased_BlockDecoderMemorySizeNeeded
00093065 T Oodle_SetConfigValues
000930cd T Oodle_SetUsageWarnings
0003839c T _ZdaPv
00038388 T _ZdlPv
0009dc3b T _ZN10__cxxabiv119__getExceptionClassEPK21_Unwind_Control_Block
0009dc35 T _ZN10__cxxabiv119__setExceptionClassEP21_Unwind_Control_Blocky
0009dc41 T _ZN10__cxxabiv121__isOurExceptionClassEPK21_Unwind_Control_Block
0008fda5 T _ZN3oo210LRM_CreateEPKhiiii
00045147 T _ZN3oo210rrIsMemsetEPKhi
0004c317 T _ZN3oo210rr_isnan_fEf
0004c3ed T _ZN3oo210rrIsPow2_AEj
0004c211 T _ZN3oo210rrlog2_F64Ed
0004c355 T _ZN3oo210rrNextPow2Ej
0004c373 T _ZN3oo210rrPrevPow2Ej
0009db4d T _ZN3oo210rrsnprintfEPciPKcz
0009dbe1 T _ZN3oo210rrvsprintfEPcPKcSt9__va_list
000923e5 T _ZN3oo211histo_countEPNS_8Histo256EPKhi
00092381 T _ZN3oo211histo_slideEPKhiRNS_8Histo256ES3_
0008fe11 T _ZN3oo211LRM_DestroyEPNS_3LRME
00090c49 W _ZN3oo211OodleDeleteINS_10LRMCascadeEEEvPT_
0004c305 T _ZN3oo211rr_isnaninfEd
0009da35 T _ZN3oo211rrvsnprintfEPciPKcSt9__va_list
00087081 W _ZN3oo211vector_baseIhNS_16vector_storage_aIhEEE6insertEjPKhS5_
000917e5 W _ZN3oo211vector_baseINS_8LRMEntryENS_14vector_storageIS1_EEE8makefit1Ej
000918e1 W _ZN3oo211vector_flexIiNS_14vector_storageIiEEE6resizeEj
000916c9 W _ZN3oo211vector_flexINS_8LRMEntryENS_14vector_storageIS1_EEE7tightenEv
00091a09 W _ZN3oo211vector_flexIPNS_3LRMENS_14vector_storageIS2_EEE6resizeEjRKS2_
00091c01 W _ZN3oo211vector_flexIPNS_3LRMENS_14vector_storageIS2_EEE9push_backERKS2_
000923c9 T _ZN3oo212histo_removeEPKhiRNS_8Histo256E
00046c79 T _ZN3oo212LZB_CompressEPKhPhiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsES1_PKNS_10LRMCascadeE
00089dc5 T _ZN3oo212newlz_vtableC1Ev
00089dc5 T _ZN3oo212newlz_vtableC2Ev
00089de5 T _ZN3oo212newlz_vtableD1Ev
00089de5 T _ZN3oo212newlz_vtableD2Ev
00044faf T _ZN3oo212rrMemSetZeroEPvi
0004c3b7 T _ZN3oo212rrNextPow2_AEj
0004c3d5 T _ZN3oo212rrPrevPow2_AEj
00099af1 T _ZN3oo212rrsprintf9kmEPcx
0009b5a1 T _ZN3oo212rrvsprintfcbEPFPcS0_PviES1_S0_PKcSt9__va_list
00060141 W _ZN3oo212void_deletorINS_4CTMFIjLi0ELi0ELi4EEEEEvPv
00052f95 W _ZN3oo212void_deletorINS_4CTMFIjLi1ELi0ELi4EEEEEvPv
000533b5 W _ZN3oo212void_deletorINS_4CTMFIjLi2ELi0ELi4EEEEEvPv
00054091 W _ZN3oo212void_deletorINS_4CTMFIjLi2ELi8ELi4EEEEEvPv
00079961 W _ZN3oo212void_deletorINS_4CTMFItLi0ELi0ELi4EEEEEvPv
00079d59 W _ZN3oo212void_deletorINS_4CTMFItLi1ELi0ELi4EEEEEvPv
0007a445 W _ZN3oo212void_deletorINS_5CTMF2IjLi4ELi8ELi8EEEEEvPv
0007a1bd W _ZN3oo212void_deletorINS_5CTMF2ItLi4ELi0ELi4EEEEEvPv
00052211 W _ZN3oo212void_deletorINS_8FastCTMFIjEEEEvPv
00052c81 W _ZN3oo212void_deletorINS_8FastCTMFItEEEEvPv
0009011d T _ZN3oo213LRM_FillMergeEPNS_3LRMEPKS0_S3_i
0008fe89 T _ZN3oo213LRM_FindMatchEPKNS_3LRMEjPKhS4_Pii
00092f65 T _ZN3oo213ooLogErrorPreEv
0004c38b T _ZN3oo213rrClosestPow2Ej
0004c2e1 T _ZN3oo213rrIlog2roundfEf
0004c2f5 T _ZN3oo213rr_isnaninf_fEf
0008f13d T _ZN3oo213rrlog2_bk_U64Ey
0009dc15 T _ZN3oo213rrLog_DisableEv
00044fab T _ZN3oo213rrMemCpyLargeEPvPKvi
00044f9b T _ZN3oo213rrMemSetLargeEPvii
00099dc9 T _ZN3oo213rrPrintfBin2CEPKhiPKc
00096031 T _ZN3oo213WeissmanScoreEdddd
000b9f90 R _ZN3oo214c_log2table_bkE
00051551 T _ZN3oo214Hydra_CompressENS_18OodleLZ_CompressorEPKhPhiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsES2_PKNS_10LRMCascadeEPNS_16rrArenaAllocatorE
000443d5 T _ZN3oo214lz_copygenericEPhii
00092f79 T _ZN3oo214ooLogErrorPostEv
00094f79 T _ZN3oo214rrCountNumSameEPKvS1_i
00097ced T _ZN3oo214rrHuffman_FreeEPNS_9rrHuffmanE
00099d51 T _ZN3oo214rrPrintfBinaryEji
00099c05 T _ZN3oo214rrPrintfCommasEy
000ba094 R _ZN3oo215c_rr_log2_tableE
000514bd T _ZN3oo215Kraken_CompressENS_18OodleLZ_CompressorEPKhPhiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsES2_PKNS_10LRMCascadeEPNS_16rrArenaAllocatorE
00090589 T _ZN3oo215LRM_CreateMergeEPKNS_3LRMES2_i
000906f9 T _ZN3oo215LRM_FillCascadeEPNS_10LRMCascadeEPKhiiiiii
0008fd55 T _ZN3oo215LRM_FillSeveralEPPNS_3LRMEPKhS4_iiii
0008f1f5 T _ZN3oo215LRM_InitialHashEPKhi
0008f267 T _ZN3oo215LRM_InitialHashEPKNS_3LRMEPKh
0008f2cf T _ZN3oo215LRM_RollHashPtrEPKNS_3LRMEjPKh
00090fcd T _ZN3oo215LRMScanner_InitEPNS_10LRMScannerEPKNS_6LRMSetEPKhS6_i
0007ce09 T _ZN3oo215newLZ_put_arrayEPhS0_PKhijfPKNS_13OodleSpeedFitEPffPNS_16rrArenaAllocatorEiPj
000930e1 T _ZN3oo215OodleCore_EnterEv
00044f91 T _ZN3oo215rrLZH_CRC_BlockEPKhi
00099c65 T _ZN3oo215rrPrintfCommasfEdi
0009b58d T _ZN3oo215rrsetseparatorsEcc
00099979 T _ZN3oo215rrsprintfcommasEPcy
0006011d W _ZN3oo215void_destructorINS_4CTMFIjLi0ELi0ELi4EEEEEvPv
00052f71 W _ZN3oo215void_destructorINS_4CTMFIjLi1ELi0ELi4EEEEEvPv
00053391 W _ZN3oo215void_destructorINS_4CTMFIjLi2ELi0ELi4EEEEEvPv
0005406d W _ZN3oo215void_destructorINS_4CTMFIjLi2ELi8ELi4EEEEEvPv
0007993d W _ZN3oo215void_destructorINS_4CTMFItLi0ELi0ELi4EEEEEvPv
00079d35 W _ZN3oo215void_destructorINS_4CTMFItLi1ELi0ELi4EEEEEvPv
0007a3cd W _ZN3oo215void_destructorINS_5CTMF2IjLi4ELi8ELi8EEEEEvPv
0007a145 W _ZN3oo215void_destructorINS_5CTMF2ItLi4ELi0ELi4EEEEEvPv
000521ed W _ZN3oo215void_destructorINS_8FastCTMFIjEEEEvPv
00052c5d W _ZN3oo215void_destructorINS_8FastCTMFItEEEEvPv
00091d49 T _ZN3oo216CodeLenOfArrayU8EPKhi
000c83e4 A _ZN3oo216fp_ooLogErrorPreE
0009b53b T _ZN3oo216histo_estimate_JERKNS_8Histo256EifPKNS_13OodleSpeedFitE
000906a1 T _ZN3oo216LRM_AllocCascadeEv
000905e9 T _ZN3oo216LRMSet_FindMatchEPKNS_6LRMSetEjPKhS4_Pii
00090685 T _ZN3oo216LRMSet_GetEndPtrEPKNS_6LRMSetE
00078009 T _ZN3oo216Mermaid_CompressENS_18OodleLZ_CompressorEPKhPhiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsES2_PKNS_10LRMCascadeEPNS_16rrArenaAllocatorE
000933c5 T _ZN3oo216rrBigHash64_SIMDEPKvi
00093dc9 T _ZN3oo216rrFloatPackToIntEfffi
00093e27 T _ZN3oo216rrFloatUnpackIntEiffi
00097aa5 T _ZN3oo216rrHuffman_CreateEiiPv
00094839 T _ZN3oo216rrLogCompressionExx
0009a485 T _ZN3oo216rrPrintfF32ArrayEPKfiPKciii
0009a2a5 T _ZN3oo216rrPrintfS32ArrayEPKiiPKcii
00099b75 T _ZN3oo216rrsprintfcommasfEPcdi
00092369 T _ZN3oo216rrSumOfHistogramEPKji
0007a971 T _ZN3oo216simd_add_u32_256EPjPKjS2_
0007b069 T _ZN3oo216simd_sub_u32_256EPjPKjS2_
0009a6cd T _ZN3oo216speedfit_get_kdeEv
00091de5 T _ZN3oo217CountHistoArrayU8EPKhiPjib
000c83e8 A _ZN3oo217fp_ooLogErrorPostE
0007c285 T _ZN3oo217histo_to_codecostEPKjPiiii
0004d0a9 T _ZN3oo217Kraken_FillVTableEPNS_12newlz_vtableENS_18OodleLZ_CompressorEiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsEPKhS8_PNS_16rrArenaAllocatorE
00090d61 T _ZN3oo217LRM_CascadeGetSetEPKNS_10LRMCascadeEPNS_6LRMSetEPKh
00090a2d T _ZN3oo217LRM_CreateCascadeEPKhiiiiii
0008f25f T _ZN3oo217LRM_GetHashLengthEPKNS_3LRME
0008f263 T _ZN3oo217LRM_GetHashMulEndEPKNS_3LRME
0009066d T _ZN3oo217LRMSet_GetBasePtrEPKNS_6LRMSetE
0004487d T _ZN3oo217LZBlockHeader_GetEPNS_13LZBlockHeaderEPKh
00044843 T _ZN3oo217LZBlockHeader_PutERKNS_13LZBlockHeaderEPh
000927fd T _ZN3oo217merge_entropysetsERNS_8vector_aINS_10entropysetEEEffiPFjRKNS_8Histo256EiEPNS_16rrArenaAllocatorE
0004332d T _ZN3oo217OodleLZ_LogBlocksEPKvii
0004c195 T _ZN3oo217rrlog2_U32_approxEj
0004c20d T _ZN3oo217rrlog2_U64_approxEy
0007985d W _ZN3oo217rrScopeArenaAlloc5AllocEiPNS_16rrArenaAllocatorE
00044771 W _ZN3oo217rrScopeArenaAllocC2EiPNS_16rrArenaAllocatorEPPv
000ba014 R _ZN3oo218c_log2tabled_bk_32E
00095e25 T _ZN3oo218counts_to_cumfreqsEPjPKji
00095f01 T _ZN3oo218EntropyOfDeltaRiceEPiiii
000599bd T _ZN3oo218Leviathan_CompressENS_18OodleLZ_CompressorEPKhPhiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsES2_PKNS_10LRMCascadeEPNS_16rrArenaAllocatorE
00090b7d T _ZN3oo218LRM_DestroyCascadeEPNS_10LRMCascadeE
00044f15 T _ZN3oo218MemsetQuantum_TestEPKhi
0006cd61 T _ZN3oo218Mermaid_FillVTableEPNS_12newlz_vtableENS_18OodleLZ_CompressorEiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsEPKhS8_PNS_16rrArenaAllocatorE
0008bcf1 T _ZN3oo218newLZ_get_excessesEPNS_11_rrVarBits_ES1_PjS2_i
0004c4c1 W _ZN3oo218newlz_scratchblock6extendEiPNS_16rrArenaAllocatorE
00092ff9 T _ZN3oo218Oodle_PlatformDescEv
00094fcd T _ZN3oo218rrCheckBuffersSameEPKvS1_i
0004c175 T _ZN3oo218rrDisplayAssertionEPKciS1_S1_
000949e1 T _ZN3oo218rrLogHighestValuesEPKjii
00044fb9 T _ZN3oo218rrMemSet32_AlignedEPvji
0004506b T _ZN3oo218rrMemSet64_AlignedEPvyi
00095e51 T _ZN3oo219EntropyOfCountsRiceEPiii
00044089 T _ZN3oo219GetLZMatchTableBitsEiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsEiiii
00044bad T _ZN3oo219LZQuantumHeader_GetEPKhS1_PNS_15LZQuantumHeaderEii
00044af5 T _ZN3oo219LZQuantumHeader_PutEPhPKNS_15LZQuantumHeaderEii
00089e1d T _ZN3oo219newlz_enc_mem_boundEPNS_12newlz_vtableEi
0007cfd9 T _ZN3oo219newLZ_get_arraylensEPKhS1_Pii
000813f5 T _ZN3oo219newLZ_get_array_rleEPKhiPhiS2_S2_
00080d95 T _ZN3oo219newLZ_put_array_rleEPhS0_PKhifPKNS_13OodleSpeedFitEPfPNS_16rrArenaAllocatorEji
00095709 T _ZN3oo219normalize_counts_v5EPjiPKjii
00095095 T _ZN3oo219normalize_counts_v6EPjiPKjii
0009333d T _ZN3oo219rrBigHash64_CombineEyy
0009dbfd T _ZN3oo219rrOutputDebugStringEPKc
0007bca5 T _ZN3oo219simd_interleave_8x2EPtiPKhS2_
0007bb95 T _ZN3oo219simd_mul_s32_sub_u8EPiiiPKh
00055af9 T _ZN3oo220Leviathan_FillVTableEPNS_12newlz_vtableENS_18OodleLZ_CompressorEiNS_24OodleLZ_CompressionLevelEPKNS_23OodleLZ_CompressOptionsEPKhS8_PNS_16rrArenaAllocatorE
00090479 T _ZN3oo220LRM_FillMergeSeveralEPPNS_3LRMES2_iii
000911bd T _ZN3oo220LRMScanner_FindMatchEPNS_10LRMScannerEPKhS3_Pi
000470cd T _ZN3oo220LZB_DecodeOneQuantumEPhS0_PKhS2_RKNS_15LZQuantumHeaderES2_iiS2_
0007d3b1 T _ZN3oo220newLZ_get_array_compEjPPhPKhS3_PiiS0_S0_
0007e0c1 T _ZN3oo220newlz_get_array_huffEPKhiPhib
00080181 T _ZN3oo220newlz_get_array_tansEPKhiPhiS2_S2_
00082b1d T _ZN3oo220newLZ_get_multiarrayEPKhS1_PhS2_PS2_PiiS4_bS2_S2_
0007d585 T _ZN3oo220newLZ_put_array_huffEPhS0_PKhiPKjfPKNS_13OodleSpeedFitEPffPjjPNS_16rrArenaAllocatorEi
0007f251 T _ZN3oo220newLZ_put_array_tansEPhS0_PKhiPKjfPKNS_13OodleSpeedFitEPfPNS_16rrArenaAllocatorE
000922dd T _ZN3oo220rrEntropyOfHistogramEPKji
00093e8f T _ZN3oo220rrGetVariableModPow2EPKhS1_Pji
00097b79 T _ZN3oo220rrHuffman_CreateCopyEPKNS_9rrHuffmanEPv
000980bb T _ZN3oo220rrHuffman_GetCodeLenEPKNS_9rrHuffmanEi
00097775 T _ZN3oo220rrHuffman_PrintCodesEPNS_9rrHuffmanE
00099f81 T _ZN3oo220rrPrintfArrayGenericEPKviiiPKciS3_S3_
00093e61 T _ZN3oo220rrPutVariableModPow2EPhji
0009a961 T _ZN3oo220speedfit_get_defaultEv
0009236d T _ZN3oo221CodeLenOfHistogram256EPKjiPKhi
000c83a4 A _ZN3oo221fp_ThreadProfiler_PopE
000c83a8 A _ZN3oo221fp_ThreadProfiler_TagE
000c83ac A _ZN3oo221g_OodleLZLegacyVTableE
000c80e0 A _ZN3oo221g_OodleLZ_LW_LRM_stepE
00089eb1 T _ZN3oo221newlz_compress_vtableEPNS_12newlz_vtableEPKhPhiS3_PKNS_10LRMCascadeEPNS_16rrArenaAllocatorE
0008a471 W _ZN3oo221newlz_encoder_scratchD2Ev
000836d5 T _ZN3oo221newLZ_get_array_splitEPKhiPhiS2_S2_
0007c801 T _ZN3oo221newLZ_put_array_histoEPhS0_PKhiPKjjfPKNS_13OodleSpeedFitEPffPNS_16rrArenaAllocatorEi
000887cd T _ZN3oo221newlz_tans_PackCountsEPNS_11_rrVarBits_EiPKjii
000432fd T _ZN3oo221OodleLZ_InitSeekTableEPNS_17OodleLZ_SeekTableENS_22OodleLZSeekTable_FlagsEi
0009210d T _ZN3oo221rrCodeLenOfHistogramTEPKjij
00092255 T _ZN3oo221rrEntropyOfHistogramTEPKjij
0007bda1 T _ZN3oo221simd_find_max_U32_256EPKj
000c83a0 A _ZN3oo222fp_ThreadProfiler_PushE
0007cc31 T _ZN3oo222newLZ_put_array_memsetEPhS0_PKhijfPKNS_13OodleSpeedFitEPfPNS_16rrArenaAllocatorE
00094269 T _ZN3oo222rrGet64VariableModPow2EPKhS1_Pyi
000980c9 T _ZN3oo222rrHuffman_PackCodeLensEPNS_9rrHuffmanEPNS_11_rrVarBits_E
000941e7 T _ZN3oo222rrPut64VariableModPow2EPhyi
0004c5bd T _ZN3oo223Kraken_DecodeOneQuantumEPhS0_PKhiS2_iPviNS_26OodleLZ_Decode_ThreadPhaseE
00090ecf T _ZN3oo223LRM_CascadeGetSet_AlignEPKNS_10LRMCascadeEPNS_6LRMSetEPKhS6_
0009069d T _ZN3oo223LRM_GetCascadeChunkSizeEPKNS_10LRMCascadeE
0009127d T _ZN3oo223LRMScannerWindowed_InitEPNS_18LRMScannerWindowedEPKNS_6LRMSetEPKhS6_i
0006491d T _ZN3oo223newLZF_decode_parse_rawEPhiS0_S0_PKhPNS_19newLZF_chunk_arraysEPi
000638a9 T _ZN3oo223newLZF_decode_parse_subEPhiS0_S0_PKhPNS_19newLZF_chunk_arraysEPi
0007cf01 T _ZN3oo223newLZ_reput_array_smallEPhiPf
00087889 T _ZN3oo223newlz_tans_Decode

=== MARKER OFFSETS === [574790]

Offset: 0x8C546
HEX: cb f6 c9 f6 de 54 34 45 da 59 ce fa ca f6 b2 da b4 da b2 9c 8d 46 d7 1c c8 fb b2 92 c8 f9 f2 40 a8 c0 cb f6 c9 f6 e9 54 b7 59 3b b3 b6 59 32 b2 1b f0 a6 6b bc 1e a4 4a b3 99 4d 98 b7 62 b1 80 f7 4a b6 99 3f f0 44 61 bb 52 36 f0 a8 60 e6 4a b6 89 a8 f6 b1 80 f7 4a b6 99 3f f0 59 61 36 f0 e6 63 b3 92 de fb e5 4a 92 9e cb f6 bb da bb da 3b a8 b3 0d bf 47 bd df b1 02 0f 5a b2 bd 42 0f 34 45 4c 5a 34 45 98 59 e6 fa ca f6 b2 da b4 da b2 9c 8d 46 94 1c e3 fb b2 92 e3 f9 f2 40 7f c0 cb f6 c9 f6 ae 54 34 45 aa 59 84 fa ca f6 b2 da b4 da b2 9c 8d 46 a7 1c 86 fb b2 92 86 f9 f2 40 ae d0 cb f6 c9 f6 b9 54 34 45 ba 59 8f fa ca f6 b2 da b4 da b2 9c 8d 46 b6 1c 88 fb b2 92 88 f9 f2 40 47 d0 cb f6 c9 f6 48 57 34 45 44 58 85 fa ca f6 b2 da b4 da b2 9c 8d 46 41 1f 87 fb b2 92 87 f9 f2 40 50 c0 cb f6 c9 f6 5b 57 34 45 54 58 87 fa ca f6 b2 da b4 da b2 9c 8d 46 50 1f 80 fb b2 92 80 f9 f2 40 66 c0 cb f6 c9 f6 6a 57 34 45 66 58 92 fa ca f6 b2 da b4 da 4c 03 ad fb ad f9 cb f6 c9 f6 a4 52 34 45 7a 58 a5 fa ca f6 b2 da b4 da 2c 03 a4 fb a4 f9 cb f6 c9 f6 b8 52 34 45 0e 58 b9 fa ca f6 b2 da b4 da 8c 03 b8 fb b8 f9 cb f6 c9 f6 b2 92 f2 40 19 d0 02 f5 34 45 06 58

Saved: /content/drive/MyDrive/LQ_ANALYSIS/OUTPUT/libextractor_deep_analysis.json

Packed bytes: 117689553
SHA256: a4b3006191a6f48baa955260b2f7efe9df8c59cbe085435220251e168c6c4043

=== FIRST 256 BYTES ===
00000000: 00 00 00 04 00 00 00 00 12 f3 eb 02 8c 0c 03 d2
00000010: 4b 89 ec 6d 50 4b 03 04 0a 00 00 08 80 a0 a8 f8
00000020: 84 44 60 24 a5 2e 52 24 ba 0a a6 4e cf f3 64 78
00000030: 77 85 a9 9a 21 0b b3 4d 69 d8 c3 67 9e 6a 01 a3
00000040: 09 c0 41 46 00 10 84 61 cc 59 59 d6 d5 f5 12 4d
00000050: 5c ef 64 ed df 1d af 54 52 1e 8f 76 1b 86 c1 c3
00000060: e8 ef 37 ce f0 d6 c8 a7 17 5d e6 eb b5 6e da 43
00000070: 91 93 af 09 cc 16 11 c1 37 dc 8d 28 29 cb 28 63
00000080: 68 0a ce 41 08 27 4d bb 2c 3f f7 c1 74 61 86 af
00000090: a7 b2 ae ae 97 08 5a ef 14 ee f6 2b 7b 55 15 d2
000000A0: 72 ce d2 eb 66 41 f2 36 03 c1 10 37 75 bb 8f b4
000000B0: fe 5a 74 0f 3a 24 7f a3 3f 12 62 8c 28 f4 53 13
000000C0: 6c 0f 94 65 34 80 62 8a 0f 0d 09 27 2d 84 8d e9
000000D0: 6f 0b 07 71 ff 07 6d f3 c4 e4 5c 67 18 a2 51 44
000000E0: 92 a5 77 4f ae 77 11 8e a6 83 53 43 46 9e 9a 12
000000F0: 0d 55 e8 36 46 53 f0 c3 7f 8c 17 06 26 4f 30 55

=== COMMON LZ4 SIGNATURES ===
LZ4_FRAME -1
LZ4_LEGACY -1
LZ4_SKIPPABLE -1

=== FIRST 64 BYTES AS ASCII ===
................K..mPK...........D`$..R$...N..dxw...!..Mi..g.j..
