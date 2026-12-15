\
\========================= ExtractInit =========================\
\
\
/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm\
\
\
Disassembly of section .text:\
\
0003e254 \<ExtractInit>:\
&#x20;  3e254:	ff42 5b9f 	vqrdmlah.s\<illegal width 8>	d21, d18, d15\
&#x20;  3e258:	02aa      	lsls	r2, r5, #10\
&#x20;  3e25a:	503f      	str	r7, [r7, r0]\
&#x20;  3e25c:	62ba      	str	r2, [r7, #40]	@ 0x28\
&#x20;  3e25e:	50ff      	str	r7, [r7, r3]\
&#x20;  3e260:	d2b2      	bcs.n	3e1c8 <\_ZdaPv+0x5e2c>\
&#x20;  3e262:	5312      	strh	r2, [r2, r4]\
&#x20;  3e264:	b236      	sxth	r6, r6\
&#x20;  3e266:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e268:	b2b2      	uxth	r2, r6\
&#x20;  3e26a:	552d      	strb	r5, [r5, r4]\
&#x20;  3e26c:	b2b2      	uxth	r2, r6\
&#x20;  3e26e:	51e2      	str	r2, [r4, r7]\
&#x20;  3e270:	b2aa      	uxth	r2, r5\
&#x20;  3e272:	a8b2      	add	r0, sp, #712	@ 0x2c8\
&#x20;  3e274:	b2aa      	uxth	r2, r5\
&#x20;  3e276:	5112      	str	r2, [r2, r4]\
&#x20;  3e278:	c2b1      	stmia	r2!, {r0, r4, r5, r7}\
&#x20;  3e27a:	5312      	strh	r2, [r2, r4]\
&#x20;  3e27c:	f2b0 5312 			@ \<UNDEFINED> instruction: 0xf2b05312\
&#x20;  3e280:	e2b3      	b.n	3e7ea \<JNI_OnLoad+0x4a>\
&#x20;  3e282:	5312      	strh	r2, [r2, r4]\
&#x20;  3e284:	32ba      	adds	r2, #186	@ 0xba\
&#x20;  3e286:	5729      	ldrsb	r1, [r5, r4]\
&#x20;  3e288:	e3ef      	b.n	3ea6a \<JNI_OnLoad+0x2ca>\
&#x20;  3e28a:	594d      	ldr	r5, [r1, r5]\
&#x20;  3e28c:	a2d2      	add	r2, pc, #840	@ (adr r2, 3e5d8 \<ExtractFile2+0x24c>)\
&#x20;  3e28e:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e290:	b2e2      	uxtb	r2, r4\
&#x20;  3e292:	4072      	eors	r2, r6\
&#x20;  3e294:	92ee      	str	r2, [sp, #952]	@ 0x3b8\
&#x20;  3e296:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e298:	82b6      	strh	r6, [r6, #20]\
&#x20;  3e29a:	5312      	strh	r2, [r2, r4]\
&#x20;  3e29c:	a2b3      	add	r2, pc, #716	@ (adr r2, 3e56c \<ExtractFile2+0x1e0>)\
&#x20;  3e29e:	523d      	strh	r5, [r7, r0]\
&#x20;  3e2a0:	92b0      	str	r2, [sp, #704]	@ 0x2c0\
&#x20;  3e2a2:	552d      	strb	r5, [r5, r4]\
&#x20;  3e2a4:	b2b2      	uxth	r2, r6\
&#x20;  3e2a6:	5733      	ldrsb	r3, [r6, r4]\
&#x20;  3e2a8:	a2b4      	add	r2, pc, #720	@ (adr r2, 3e57c \<ExtractFile2+0x1f0>)\
&#x20;  3e2aa:	5312      	strh	r2, [r2, r4]\
&#x20;  3e2ac:	92ba      	str	r2, [sp, #744]	@ 0x2e8\
&#x20;  3e2ae:	5030      	str	r0, [r6, r0]\
&#x20;  3e2b0:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  3e2b2:	5732      	ldrsb	r2, [r6, r4]\
&#x20;  3e2b4:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  3e2b6:	5112      	str	r2, [r2, r4]\
&#x20;  3e2b8:	b332      	cbz	r2, 3e308 \<ExtractUnInit+0x4>\
&#x20;  3e2ba:	5a3f      	ldrh	r7, [r7, r0]\
&#x20;  3e2bc:	92a6      	str	r2, [sp, #664]	@ 0x298\
&#x20;  3e2be:	5732      	ldrsb	r2, [r6, r4]\
&#x20;  3e2c0:	92b6      	str	r2, [sp, #728]	@ 0x2d8\
&#x20;  3e2c2:	5032      	str	r2, [r6, r0]\
&#x20;  3e2c4:	b83d      			@ \<UNDEFINED> instruction: 0xb83d\
&#x20;  3e2c6:	46f0      	mov	r8, lr\
&#x20;  3e2c8:	92b7      	str	r2, [sp, #732]	@ 0x2dc\
&#x20;  3e2ca:	5312      	strh	r2, [r2, r4]\
&#x20;  3e2cc:	bafc      	revsh	r4, r7\
&#x20;  3e2ce:	59b2      	ldr	r2, [r6, r6]\
&#x20;  3e2d0:	b296      	uxth	r6, r2\
&#x20;  3e2d2:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e2d4:	b2b2      	uxth	r2, r6\
&#x20;  3e2d6:	552d      	strb	r5, [r5, r4]\
&#x20;  3e2d8:	a292      	add	r2, pc, #584	@ (adr r2, 3e524 \<ExtractFile2+0x198>)\
&#x20;  3e2da:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e2dc:	b2b3      	uxth	r3, r6\
&#x20;  3e2de:	5032      	str	r2, [r6, r0]\
&#x20;  3e2e0:	a2b3      	add	r2, pc, #716	@ (adr r2, 3e5b0 \<ExtractFile2+0x224>)\
&#x20;  3e2e2:	523d      	strh	r5, [r7, r0]\
&#x20;  3e2e4:	b2b2      	uxth	r2, r6\
&#x20;  3e2e6:	5733      	ldrsb	r3, [r6, r4]\
&#x20;  3e2e8:	62aa      	str	r2, [r5, #40]	@ 0x28\
&#x20;  3e2ea:	50f9      	str	r1, [r7, r3]\
&#x20;  3e2ec:	3f42      	subs	r7, #66	@ 0x42\
&#x20;  3e2ee:	5a0f      	ldrh	r7, [r1, r0]\
&#x20;  3e2f0:	13be      	asrs	r6, r7, #14\
&#x20;  3e2f2:	b2ba      	uxth	r2, r7\
&#x20;  3e2f4:	126e      	asrs	r6, r5, #9\
&#x20;  3e2f6:	b2ba      	uxth	r2, r7\
&#x20;  3e2f8:	24ca      	movs	r4, #202	@ 0xca\
&#x20;  3e2fa:	b2ba      	uxth	r2, r7\
&#x20;  3e2fc:	1212      	asrs	r2, r2, #8\
&#x20;  3e2fe:	b2ba      	uxth	r2, r7\
&#x20;  3e300:	1226      	asrs	r6, r4, #8\
&#x20;  3e302:	b2ba      	uxth	r2, r7\
\
\
\========================= ExtractUnInit =========================\
\
\
/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm\
\
\
Disassembly of section .text:\
\
0003e304 \<ExtractUnInit>:\
&#x20;  3e304:	fea2 5b9f 	mcr2	11, 5, r5, cr2, cr15, {4}	@ \<UNPREDICTABLE>\
&#x20;  3e308:	02ba      	lsls	r2, r7, #10\
&#x20;  3e30a:	503f      	str	r7, [r7, r0]\
&#x20;  3e30c:	f2e6 572d 			@ \<UNDEFINED> instruction: 0xf2e6572d\
&#x20;  3e310:	b2e6      	uxtb	r6, r4\
&#x20;  3e312:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e314:	f2b6 523d 			@ \<UNDEFINED> instruction: 0xf2b6523d\
&#x20;  3e318:	b2b2      	uxth	r2, r6\
&#x20;  3e31a:	552d      	strb	r5, [r5, r4]\
&#x20;  3e31c:	b2b3      	uxth	r3, r6\
&#x20;  3e31e:	50e2      	str	r2, [r4, r3]\
&#x20;  3e320:	b2b2      	uxth	r2, r6\
&#x20;  3e322:	5736      	ldrsb	r6, [r6, r4]\
&#x20;  3e324:	3ea2      	subs	r6, #162	@ 0xa2\
&#x20;  3e326:	7a0f      	ldrb	r7, [r1, #8]\
&#x20;  3e328:	b2f2      	uxtb	r2, r6\
&#x20;  3e32a:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e32c:	b2b2      	uxth	r2, r6\
&#x20;  3e32e:	552d      	strb	r5, [r5, r4]\
&#x20;  3e330:	ba8e      	hlt	0x000e\
&#x20;  3e332:	59b2      	ldr	r2, [r6, r6]\
&#x20;  3e334:	b28a      	uxth	r2, r1\
&#x20;  3e336:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e338:	b2b2      	uxth	r2, r6\
&#x20;  3e33a:	552d      	strb	r5, [r5, r4]\
&#x20;  3e33c:	b2b2      	uxth	r2, r6\
&#x20;  3e33e:	51e2      	str	r2, [r4, r7]\
&#x20;  3e340:	b2b0      	uxth	r0, r6\
&#x20;  3e342:	b8b2      			@ \<UNDEFINED> instruction: 0xb8b2\
&#x20;  3e344:	a2b2      	add	r2, pc, #712	@ (adr r2, 3e610 \<ExtractFile2+0x284>)\
&#x20;  3e346:	5722      	ldrsb	r2, [r4, r4]\
&#x20;  3e348:	a2aa      	add	r2, pc, #680	@ (adr r2, 3e5f4 \<ExtractFile2+0x268>)\
&#x20;  3e34a:	5723      	ldrsb	r3, [r4, r4]\
&#x20;  3e34c:	4d83      	ldr	r5, [pc, #524]	@ (3e55c \<ExtractFile2+0x1d0>)\
&#x20;  3e34e:	539d      	strh	r5, [r3, r6]\
&#x20;  3e350:	b292      	uxth	r2, r2\
&#x20;  3e352:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e354:	a2b2      	add	r2, pc, #712	@ (adr r2, 3e620 \<ExtractFile2+0x294>)\
&#x20;  3e356:	5112      	str	r2, [r2, r4]\
&#x20;  3e358:	a2b2      	add	r2, pc, #712	@ (adr r2, 3e624 \<ExtractFile2+0x298>)\
&#x20;  3e35a:	5736      	ldrsb	r6, [r6, r4]\
&#x20;  3e35c:	b2b2      	uxth	r2, r6\
&#x20;  3e35e:	523d      	strh	r5, [r7, r0]\
&#x20;  3e360:	a2b2      	add	r2, pc, #712	@ (adr r2, 3e62c \<ExtractFile2+0x2a0>)\
&#x20;  3e362:	5732      	ldrsb	r2, [r6, r4]\
&#x20;  3e364:	3ea2      	subs	r6, #162	@ 0xa2\
&#x20;  3e366:	5a0f      	ldrh	r7, [r1, r0]\
&#x20;  3e368:	12d2      	asrs	r2, r2, #11\
&#x20;  3e36a:	b2ba      	uxth	r2, r7\
&#x20;  3e36c:	12ee      	asrs	r6, r5, #11\
&#x20;  3e36e:	b2ba      	uxth	r2, r7\
&#x20;  3e370:	12fe      	asrs	r6, r7, #11\
&#x20;  3e372:	b2ba      	uxth	r2, r7\
&#x20;  3e374:	12f2      	asrs	r2, r6, #11\
&#x20;  3e376:	b2ba      	uxth	r2, r7\
&#x20;  3e378:	12ae      	asrs	r6, r5, #10\
&#x20;  3e37a:	b2ba      	uxth	r2, r7\
\
\
\========================= ExtractFile =========================\
\
\
/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm\
\
\
Disassembly of section .text:\
\
0003e37c \<ExtractFile>:\
&#x20;  3e37c:	92b6      	str	r2, [sp, #728]	@ 0x2d8\
&#x20;  3e37e:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e380:	92b0      	str	r2, [sp, #704]	@ 0x2c0\
&#x20;  3e382:	552d      	strb	r5, [r5, r4]\
&#x20;  3e384:	b10d      	cbz	r5, 3e38a \<ExtractFile+0xe>\
&#x20;  3e386:	58b2      	ldr	r2, [r6, r2]\
&#x20;  3e388:	2d4a      	cmp	r5, #74	@ 0x4a\
&#x20;  3e38a:	b2ba      	uxth	r2, r7\
\
\
\========================= ExtractFile2 =========================\
\
\
/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm\
\
\
Disassembly of section .text:\
\
0003e38c \<ExtractFile2>:\
&#x20;  3e38c:	82b6      	strh	r6, [r6, #20]\
&#x20;  3e38e:	572d      	ldrsb	r5, [r5, r4]\
&#x20;  3e390:	82b1      	strh	r1, [r6, #20]\
&#x20;  3e392:	552d      	strb	r5, [r5, r4]\
&#x20;  3e394:	b0e0      	sub	sp, #384	@ 0x180\
&#x20;  3e396:	58b2      	ldr	r2, [r6, r2]\
&#x20;  3e398:	2d5a      	cmp	r5, #90	@ 0x5a\
&#x20;  3e39a:	b2ba      	uxth	r2, r7\
\
\
\========================= OodleLZ_Decompress =========================\
\
\
/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm\
\
\
Disassembly of section .text:\
\
00041af0 \<OodleLZ_Decompress>:\
&#x20;  41af0:	0742      	lsls	r2, r0, #29\
&#x20;  41af2:	1db1      	adds	r1, r6, #6\
&#x20;  41af4:	5b9f      	ldrh	r7, [r3, r6]\
&#x20;  41af6:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  41af8:	0223      	lsls	r3, r4, #8\
&#x20;  41afa:	f4be 4a6d 			@ \<UNDEFINED> instruction: 0xf4be4a6d\
&#x20;  41afe:	a486      	add	r4, pc, #536	@ (adr r4, 41d18 \<OodleLZ_Decompress+0x228>)\
&#x20;  41b00:	f433 4a6d 	bics.w	sl, r3, #60672	@ 0xed00\
&#x20;  41b04:	b49e      	push	{r1, r2, r3, r4, r7}\
&#x20;  41b06:	f6cb f428 	bl	ffb0d35a <\_end+0xffa42d32>\
&#x20;  41b0a:	f6ca f421 	bl	ffb0c350 <\_end+0xffa41d28>\
&#x20;  41b0e:	dabb      	bge.n	41a88 \<OodleLZDecoder_DecodeSome+0xd84>\
&#x20;  41b10:	dab2      	bge.n	41a78 \<OodleLZDecoder_DecodeSome+0xd74>\
&#x20;  41b12:	dab2      	bge.n	41a7a \<OodleLZDecoder_DecodeSome+0xd76>\
&#x20;  41b14:	dabb      	bge.n	41a8e \<OodleLZDecoder_DecodeSome+0xd8a>\
&#x20;  41b16:	4af5      	ldr	r2, [pc, #980]	@ (41eec \<OodleLZ_Decompress+0x3fc>)\
&#x20;  41b18:	be96      	bkpt	0x0096\
&#x20;  41b1a:	01db      	lsls	r3, r3, #7\
&#x20;  41b1c:	4a6d      	ldr	r2, [pc, #436]	@ (41cd4 \<OodleLZ_Decompress+0x1e4>)\
&#x20;  41b1e:	b4aa      	push	{r1, r3, r5, r7}\
&#x20;  41b20:	90b2      	str	r0, [sp, #712]	@ 0x2c8\
&#x20;  41b22:	91b2      	str	r1, [sp, #712]	@ 0x2c8\
&#x20;  41b24:	f6ca f53a 	bl	ffb0c59c <\_end+0xffa41f74>\
&#x20;  41b28:	f4b7 4309 			@ \<UNDEFINED> instruction: 0xf4b74309\
&#x20;  41b2c:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  41b2e:	629a      	str	r2, [r3, #40]	@ 0x28\
&#x20;  41b30:	430b      	orrs	r3, r1\
&#x20;  41b32:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  41b34:	42b2      	cmp	r2, r6\
&#x20;  41b36:	306e      	adds	r0, #110	@ 0x6e\
&#x20;  41b38:	4308      	orrs	r0, r1\
&#x20;  41b3a:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  41b3c:	6281      	str	r1, [r0, #40]	@ 0x28\
&#x20;  41b3e:	dbc8      	blt.n	41ad2 \<OodleLZ_Compressor_GetName+0xa>\
&#x20;  41b40:	98b2      	ldr	r0, [sp, #712]	@ 0x2c8\
&#x20;  41b42:	62f4      	str	r4, [r6, #44]	@ 0x2c\
&#x20;  41b44:	44fd      	add	sp, pc\
&#x20;  41b46:	c24d      	stmia	r2!, {r0, r2, r3, r6}\
&#x20;  41b48:	5919      	ldr	r1, [r3, r4]\
&#x20;  41b4a:	b3b0      	cbz	r0, 41bba \<OodleLZ_Decompress+0xca>\
&#x20;  41b4c:	4072      	eors	r2, r6\
&#x20;  41b4e:	b2b1      	uxth	r1, r6\
&#x20;  41b50:	f0b3 62f6 			@ \<UNDEFINED> instruction: 0xf0b362f6\
&#x20;  41b54:	4563      	cmp	r3, ip\
&#x20;  41b56:	5a96      	ldrh	r6, [r2, r2]\
&#x20;  41b58:	4a6d      	ldr	r2, [pc, #436]	@ (41d10 \<OodleLZ_Decompress+0x220>)\
&#x20;  41b5a:	b752      			@ \<UNDEFINED> instruction: 0xb752\
&#x20;  41b5c:	f6ca dab2 	bl	ff70c0c4 <\_end+0xff641a9c>\
&#x20;  41b60:	dab4      	bge.n	41acc \<OodleLZ_Compressor_GetName+0x4>\
&#x20;  41b62:	0124      	lsls	r4, r4, #4\
&#x20;  41b64:	4a6d      	ldr	r2, [pc, #436]	@ (41d1c \<OodleLZ_Decompress+0x22c>)\
&#x20;  41b66:	a76a      	add	r7, pc, #424	@ (adr r7, 41d10 \<OodleLZ_Decompress+0x220>)\
&#x20;  41b68:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  41b6a:	4a6d      	ldr	r2, [pc, #436]	@ (41d20 \<OodleLZ_Decompress+0x230>)\
&#x20;  41b6c:	876a      	strh	r2, [r5, #58]	@ 0x3a\
&#x20;  41b6e:	40f2      	lsrs	r2, r6\
&#x20;  41b70:	e076      	b.n	41c60 \<OodleLZ_Decompress+0x170>\
&#x20;  41b72:	f6cb f6c9 	bl	ffb0d908 <\_end+0xffa432e0>\
&#x20;  41b76:	5295      	strh	r5, [r2, r2]\
&#x20;  41b78:	42fd      	cmn	r5, r7\
&#x20;  41b7a:	874d      	strh	r5, [r1, #58]	@ 0x3a\
&#x20;  41b7c:	4309      	orrs	r1, r1\
&#x20;  41b7e:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  41b80:	6364      	str	r4, [r4, #52]	@ 0x34\
&#x20;  41b82:	4563      	cmp	r3, ip\
&#x20;  41b84:	5abc      	ldrh	r4, [r7, r2]\
&#x20;  41b86:	4a6d      	ldr	r2, [pc, #436]	@ (41d3c \<OodleLZ_Decompress+0x24c>)\
&#x20;  41b88:	b4fe      	push	{r1, r2, r3, r4, r5, r6, r7}\
&#x20;  41b8a:	f6ca dab2 	bl	ff70c0f2 <\_end+0xff641aca>\
&#x20;  41b8e:	dab4      	bge.n	41afa \<OodleLZ_Decompress+0xa>\
&#x20;  41b90:	036c      	lsls	r4, r5, #13\
&#x20;  41b92:	4a6d      	ldr	r2, [pc, #436]	@ (41d48 \<OodleLZ_Decompress+0x258>)\
&#x20;  41b94:	a4f6      	add	r4, pc, #984	@ (adr r4, 41f70 \<OodleLZ_Decompress+0x480>)\
&#x20;  41b96:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  41b98:	4a6d      	ldr	r2, [pc, #436]	@ (41d50 \<OodleLZ_Decompress+0x260>)\
&#x20;  41b9a:	84f2      	strh	r2, [r6, #38]	@ 0x26\
&#x20;  41b9c:	40f2      	lsrs	r2, r6\
&#x20;  41b9e:	e014      	b.n	41bca \<OodleLZ_Decompress+0xda>\
&#x20;  41ba0:	f6cb f6c9 	bl	ffb0d936 <\_end+0xffa4330e>\
&#x20;  41ba4:	52a2      	strh	r2, [r4, r2]\
&#x20;  41ba6:	4562      	cmp	r2, ip\
&#x20;  41ba8:	5d4e      	ldrb	r6, [r1, r5]\
&#x20;  41baa:	4a6d      	ldr	r2, [pc, #436]	@ (41d60 \<OodleLZ_Decompress+0x270>)\
&#x20;  41bac:	b4a2      	push	{r1, r5, r7}\
&#x20;  41bae:	f6ca dab2 	bl	ff70c116 <\_end+0xff641aee>\
&#x20;  41bb2:	dab4      	bge.n	41b1e \<OodleLZ_Decompress+0x2e>\
&#x20;  41bb4:	03fc      	lsls	r4, r7, #15\
&#x20;  41bb6:	4a6d      	ldr	r2, [pc, #436]	@ (41d6c \<OodleLZ_Decompress+0x27c>)\
&#x20;  41bb8:	a4ba      	add	r4, pc, #744	@ (adr r4, 41ea4 \<OodleLZ_Decompress+0x3b4>)\
&#x20;  41bba:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  41bbc:	4a6d      	ldr	r2, [pc, #436]	@ (41d74 \<OodleLZ_Decompress+0x284>)\
&#x20;  41bbe:	84b6      	strh	r6, [r6, #36]	@ 0x24\
&#x20;  41bc0:	40f2      	lsrs	r2, r6\
&#x20;  41bc2:	e019      	b.n	41bf8 \<OodleLZ_Decompress+0x108>\
&#x20;  41bc4:	f6cb f6c9 	bl	ffb0d95a <\_end+0xffa43332>\
&#x20;  41bc8:	f502 4562 	add.w	r5, r2, #57856	@ 0xe200\
&#x20;  41bcc:	5d42      	ldrb	r2, [r0, r5]\
&#x20;  41bce:	96b2      	str	r6, [sp, #712]	@ 0x2c8\
&#x20;  41bd0:	5208      	strh	r0, [r1, r0]\
&#x20;  41bd2:	94b2      	str	r4, [sp, #712]	@ 0x2c8\
&#x20;  41bd4:	4af5      	ldr	r2, [pc, #980]	@ (41fac \<OodleLZ_Decompress+0x4bc>)\
&#x20;  41bd6:	eef2 4af5 			@ \<UNDEFINED> instruction: 0xeef24af5\
&#x20;  41bda:	0efa      	lsrs	r2, r7, #27\
&#x20;  41bdc:	52b6      	strh	r6, [r6, r2]\
&#x20;  41bde:	4af5      	ldr	r2, [pc, #980]	@ (41fb4 \<OodleLZ_Decompress+0x4c4>)\
&#x20;  41be0:	9efa      	ldr	r6, [sp, #1000]	@ 0x3e8\
&#x20;  41be2:	f4bc 4af5 			@ \<UNDEFINED> instruction: 0xf4bc4af5\
&#x20;  41be6:	eef2 f4fa 	mrc	4, 7, APSR_nzcv, cr2, cr10, {7}\
&#x20;  41bea:	f493 f4e0 	bl	ff8d55ae <\_end+0xff80af86>\
&#x20;  41bee:	db0f      	blt.n	41c10 \<OodleLZ_Decompress+0x120>\
&#x20;  41bf0:	4af5      	ldr	r2, [pc, #980]	@ (41fc8 \<OodleLZ_Decompress+0x4d8>)\
&#x20;  41bf2:	fe8e 4563 	cdp2	5, 8, cr4, cr14, cr3, {3}\
&#x20;  41bf6:	5a9c      	ldrh	r4, [r3, r2]\
&#x20;  41bf8:	59b4      	ldr	r4, [r6, r6]\
&#x20;  41bfa:	b6b8      			@ \<UNDEFINED> instruction: 0xb6b8\
&#x20;  41bfc:	f432 43ba 	bics.w	r3, r2, #23808	@ 0x5d00\
&#x20;  41c00:	b2b3      	uxth	r3, r6\
&#x20;  41c02:	9fb3      	ldr	r7, [sp, #716]	@ 0x2cc\
&#x20;  41c04:	4af5      	ldr	r2, [pc, #980]	@ (41fdc \<OodleLZ_Decompress+0x4ec>)\
&#x20;  41c06:	def6      	udf	#246	@ 0xf6\
&#x20;  41c08:	0d0a      	lsrs	r2, r1, #20\
&#x20;  41c0a:	f497 9ab2 	b.w	ff4d9172 <\_end+0xff40eb4a>\
&#x20;  41c0e:	4af5      	ldr	r2, [pc, #980]	@ (41fe4 \<OodleLZ_Decompress+0x4f4>)\
&#x20;  41c10:	eefe 42b2 	mrc	2, 7, r4, cr14, cr2, {5}\
&#x20;  41c14:	3224      	adds	r2, #36	@ 0x24\
&#x20;  41c16:	da0a      	bge.n	41c2e \<OodleLZ_Decompress+0x13e>\
&#x20;  41c18:	9ab3      	ldr	r2, [sp, #716]	@ 0x2cc\
&#x20;  41c1a:	0db0      	lsrs	r0, r6, #22\
&#x20;  41c1c:	44f1      	add	r9, lr\
&#x20;  41c1e:	c2aa      	stmia	r2!, {r1, r3, r5, r7}\
&#x20;  41c20:	4892      	ldr	r0, [pc, #584]	@ (41e6c \<OodleLZ_Decompress+0x37c>)\
&#x20;  41c22:	42ba      	cmp	r2, r7\
&#x20;  41c24:	58ed      	ldr	r5, [r5, r3]\
&#x20;  41c26:	c272      	stmia	r2!, {r1, r4, r5, r6}\
&#x20;  41c28:	62fa      	str	r2, [r7, #44]	@ 0x2c\
&#x20;  41c2a:	d84f      	bhi.n	41ccc \<OodleLZ_Decompress+0x1dc>\
&#x20;  41c2c:	93b1      	str	r3, [sp, #708]	@ 0x2c4\
&#x20;  41c2e:	d8cc      	bhi.n	41bca \<OodleLZ_Decompress+0xda>\
&#x20;  41c30:	9fb2      	ldr	r7, [sp, #712]	@ 0x2c8\
&#x20;  41c32:	0daa      	lsrs	r2, r5, #22\
&#x20;  41c34:	9fb1      	ldr	r7, [sp, #708]	@ 0x2c4\
&#x20;  41c36:	63e5      	str	r5, [r4, #60]	@ 0x3c\
&#x20;  41c38:	40f2      	lsrs	r2, r6\
&#x20;  41c3a:	f255 4892 			@ \<UNDEFINED> instruction: 0xf2554892\
&#x20;  41c3e:	42ba      	cmp	r2, r7\
&#x20;  41c40:	b572      	push	{r1, r4, r5, r6, lr}\
&#x20;  41c42:	62b9      	str	r1, [r7, #40]	@ 0x28\
&#x20;  41c44:	4a6d      	ldr	r2, [pc, #436]	@ (41dfc \<OodleLZ_Decompress+0x30c>)\
&#x20;  41c46:	b7be      			@ \<UNDEFINED> instruction: 0xb7be\
&#x20;  41c48:	f6ca dab2 	bl	ff70c1b0 <\_end+0xff641b88>\
&#x20;  41c4c:	d9b2      	bls.n	41bb4 \<OodleLZ_Decompress+0xc4>\
&#x20;  41c4e:	0b9a      	lsrs	r2, r3, #14\
&#x20;  41c50:	4ae5      	ldr	r2, [pc, #916]	@ (41fe8 \<OodleLZ_Decompress+0x4f8>)\
&#x20;  41c52:	ae8e      	add	r6, sp, #568	@ 0x238\
&#x20;  41c54:	f4fa 454d 			@ \<UNDEFINED> instruction: 0xf4fa454d\
&#x20;  41c58:	4c05      	ldr	r4, [pc, #20]	@ (41c70 \<OodleLZ_Decompress+0x180>)\
&#x20;  41c5a:	52c0      	strh	r0, [r0, r3]\
&#x20;  41c5c:	4af5      	ldr	r2, [pc, #980]	@ (42034 \<OodleLZ_Decompress+0x544>)\
&#x20;  41c5e:	aeea      	add	r6, sp, #936	@ 0x3a8\
&#x20;  41c60:	0230      	lsls	r0, r6, #8\
&#x20;  41c62:	4315      	orrs	r5, r2\
&#x20;  41c64:	b29a      	uxth	r2, r3\
&#x20;  41c66:	f487 a554 	bcs.w	fff89712 <\_end+0xffebf0ea>\
&#x20;  41c6a:	22b2      	movs	r2, #178	@ 0xb2\
&#x20;  41c6c:	f4f2 f490 	bl	ff934590 <\_end+0xff869f68>\
&#x20;  41c70:	f481 454c 	eor.w	r5, r1, #52224	@ 0xcc00\
&#x20;  41c74:	4c7b      	ldr	r4, [pc, #492]	@ (41e64 \<OodleLZ_Decompress+0x374>)\
&#x20;  41c76:	02b0      	lsls	r0, r6, #10\
&#x20;  41c78:	f432 9fb2 	b.w	ff474be0 <\_end+0xff3aa5b8>\
&#x20;  41c7c:	4af5      	ldr	r2, [pc, #980]	@ (42054 \<OodleLZ_Decompress+0x564>)\
&#x20;  41c7e:	eee6 4af5 			@ \<UNDEFINED> instruction: 0xeee64af5\
&#x20;  41c82:	fee2 4af5 	mcr2	10, 7, r4, cr2, cr5, {7}	@ \<UNPREDICTABLE>\
&#x20;  41c86:	deee      	udf	#238	@ 0xee\
&#x20;  41c88:	62c8      	str	r0, [r1, #44]	@ 0x2c\
&#x20;  41c8a:	d80c      	bhi.n	41ca6 \<OodleLZ_Decompress+0x1b6>\
&#x20;  41c8c:	43ba      	bics	r2, r7\
&#x20;  41c8e:	b2a2      	uxth	r2, r4\
&#x20;  41c90:	f002 41f2 	and.w	r1, r2, #2030043136	@ 0x79000000\
&#x20;  41c94:	3235      	adds	r2, #53	@ 0x35\
&#x20;  41c96:	4562      	cmp	r2, ip\
&#x20;  41c98:	5d36      	ldrb	r6, [r6, r4]\
&#x20;  41c9a:	4a6d      	ldr	r2, [pc, #436]	@ (41e50 \<OodleLZ_Decompress+0x360>)\
&#x20;  41c9c:	b60e      			@ \<UNDEFINED> instruction: 0xb60e\
&#x20;  41c9e:	f6ca dab2 	bl	ff70c206 <\_end+0xff641bde>\
&#x20;  41ca2:	dab4      	bge.n	41c0e \<OodleLZ_Decompress+0x11e>\
&#x20;  41ca4:	9cb2      	ldr	r4, [sp, #712]	@ 0x2c8\
&#x20;  41ca6:	62f8      	str	r0, [r7, #44]	@ 0x2c\
&#x20;  41ca8:	4a6d      	ldr	r2, [pc, #436]	@ (41e60 \<OodleLZ_Decompress+0x370>)\
&#x20;  41caa:	a602      	add	r6, pc, #8	@ (adr r6, 41cb4 \<OodleLZ_Decompress+0x1c4>)\
&#x20;  41cac:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  41cae:	4a6d      	ldr	r2, [pc, #436]	@ (41e64 \<OodleLZ_Decompress+0x374>)\
&#x20;  41cb0:	8602      	strh	r2, [r0, #48]	@ 0x30\
&#x20;  41cb2:	46fd      	mov	sp, pc\
&#x20;  41cb4:	d071      	beq.n	41d9a \<OodleLZ_Decompress+0x2aa>\
&#x20;  41cb6:	f6cb f6c9 	bl	ffb0da4c <\_end+0xffa43424>\
&#x20;  41cba:	528d      	strh	r5, [r1, r2]\
&#x20;  41cbc:	4562      	cmp	r2, ip\
&#x20;  41cbe:	5dc2      	ldrb	r2, [r0, r7]\
&#x20;  41cc0:	4a6d      	ldr	r2, [pc, #436]	@ (41e78 \<OodleLZ_Decompress+0x388>)\
&#x20;  41cc2:	b65e      			@ \<UNDEFINED> instruction: 0xb65e\
&#x20;  41cc4:	4ae5      	ldr	r2, [pc, #916]	@ (4205c \<OodleLZ_Decompress+0x56c>)\
&#x20;  41cc6:	eef2 f6ca 	cdp	6, 15, cr15, cr2, cr10, {6}\
&#x20;  41cca:	dab2      	bge.n	41c32 \<OodleLZ_Decompress+0x142>\
&#x20;  41ccc:	dab4      	bge.n	41c38 \<OodleLZ_Decompress+0x148>\
&#x20;  41cce:	9cb2      	ldr	r4, [sp, #712]	@ 0x2c8\
&#x20;  41cd0:	468d      	mov	sp, r1\
&#x20;  41cd2:	1dc9      	adds	r1, r1, #7\
&#x20;  41cd4:	4a6d      	ldr	r2, [pc, #436]	@ (41e8c \<OodleLZ_Decompress+0x39c>)\
&#x20;  41cd6:	a66e      	add	r6, pc, #440	@ (adr r6, 41e90 \<OodleLZ_Decompress+0x3a0>)\
&#x20;  41cd8:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  41cda:	4a6d      	ldr	r2, [pc, #436]	@ (41e90 \<OodleLZ_Decompress+0x3a0>)\
&#x20;  41cdc:	866e      	strh	r6, [r5, #50]	@ 0x32\
&#x20;  41cde:	40f2      	lsrs	r2, r6\
&#x20;  41ce0:	e06e      	b.n	41dc0 \<OodleLZ_Decompress+0x2d0>\
&#x20;  41ce2:	f6cb f6c9 	bl	ffb0da78 <\_end+0xffa43450>\
&#x20;  41ce6:	55dd      	strb	r5, [r3, r7]\
&#x20;  41ce8:	acda      	add	r4, sp, #872	@ 0x368\
&#x20;  41cea:	9ab0      	ldr	r2, [sp, #704]	@ 0x2c0\
&#x20;  41cec:	61bd      	str	r5, [r7, #24]\
&#x20;  41cee:	4a6d      	ldr	r2, [pc, #436]	@ (41ea4 \<OodleLZ_Decompress+0x3b4>)\
&#x20;  41cf0:	b6ea      			@ \<UNDEFINED> instruction: 0xb6ea\
&#x20;  41cf2:	40f2      	lsrs	r2, r6\
&#x20;  41cf4:	e359      	b.n	423aa \<OodleLZ_GetAllChunksCompressor+0x1ba>\
&#x20;  41cf6:	4a6d      	ldr	r2, [pc, #436]	@ (41eac \<OodleLZ_Decompress+0x3bc>)\
&#x20;  41cf8:	96e6      	str	r6, [sp, #920]	@ 0x398\
&#x20;  41cfa:	4a6d      	ldr	r2, [pc, #436]	@ (41eb0 \<OodleLZ_Decompress+0x3c0>)\
&#x20;  41cfc:	86e6      	strh	r6, [r4, #54]	@ 0x36\
&#x20;  41cfe:	f6ca f6c8 	bl	ffb0ca92 <\_end+0xffa4246a>\
&#x20;  41d02:	f6c9 4562 	movt	r5, #40034	@ 0x9c62\
&#x20;  41d06:	5d1e      	ldrb	r6, [r3, r4]\
&#x20;  41d08:	9ab2      	ldr	r2, [sp, #712]	@ 0x2c8\
&#x20;  41d0a:	42f2      	cmn	r2, r6\
&#x20;  41d0c:	30b0      	adds	r0, #176	@ 0xb0\
&#x20;  41d0e:	46fd      	mov	sp, pc\
&#x20;  41d10:	e2de      	b.n	422d0 \<OodleLZ_GetAllChunksCompressor+0xe0>\
&#x20;  41d12:	4892      	ldr	r0, [pc, #584]	@ (41f5c \<OodleLZ_Decompress+0x46c>)\
&#x20;  41d14:	42ba      	cmp	r2, r7\
&#x20;  41d16:	b572      	push	{r1, r4, r5, r6, lr}\
&#x20;  41d18:	63e6      	str	r6, [r4, #60]	@ 0x3c\
&#x20;  41d1a:	4562      	cmp	r2, ip\
&#x20;  41d1c:	5df0      	ldrb	r0, [r6, r7]\
&#x20;  41d1e:	4a6d      	ldr	r2, [pc, #436]	@ (41ed4 \<OodleLZ_Decompress+0x3e4>)\
&#x20;  41d20:	b636      			@ \<UNDEFINED> instruction: 0xb636\
&#x20;  41d22:	f6ca dab2 	bl	ff70c28a <\_end+0xff641c62>\
&#x20;  41d26:	dab4      	bge.n	41c92 \<OodleLZ_Decompress+0x1a2>\
&#x20;  41d28:	03fc      	lsls	r4, r7, #15\
&#x20;  41d2a:	4a6d      	ldr	r2, [pc, #436]	@ (41ee0 \<OodleLZ_Decompress+0x3f0>)\
&#x20;  41d2c:	a6ce      	add	r6, pc, #824	@ (adr r6, 42068 \<OodleLZ_Decompress+0x578>)\
&#x20;  41d2e:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  41d30:	4a6d      	ldr	r2, [pc, #436]	@ (41ee8 \<OodleLZ_Decompress+0x3f8>)\
&#x20;  41d32:	86ca      	strh	r2, [r1, #54]	@ 0x36\
&#x20;  41d34:	40f2      	lsrs	r2, r6\
&#x20;  41d36:	e05d      	b.n	41df4 \<OodleLZ_Decompress+0x304>\
&#x20;  41d38:	f6cb f6c9 	bl	ffb0dace <\_end+0xffa434a6>\
&#x20;  41d3c:	f502 4562 	add.w	r5, r2, #57856	@ 0xe200\
&#x20;  41d40:	5d84      	ldrb	r4, [r0, r6]\
&#x20;  41d42:	96b2      	str	r6, [sp, #712]	@ 0x2c8\
&#x20;  41d44:	4ae5      	ldr	r2, [pc, #916]	@ (420dc \<OodleLZ_Decompress+0x5ec>)\
&#x20;  41d46:	eef2 4a6d 	vcvtb.f32.f16	s9, s27\
&#x20;  41d4a:	b626      			@ \<UNDEFINED> instruction: 0xb626\
&#x20;  41d4c:	f6ca dab2 	bl	ff70c2b4 <\_end+0xff641c8c>\
&#x20;  41d50:	dab3      	bge.n	41cba \<OodleLZ_Decompress+0x1ca>\
&#x20;  41d52:	9bb2      	ldr	r3, [sp, #712]	@ 0x2c8\
&#x20;  41d54:	0dae      	lsrs	r6, r5, #22\
&#x20;  41d56:	f49a f53a 	bl	ff8dc7ce <\_end+0xff8121a6>\
&#x20;  41d5a:	4a6d      	ldr	r2, [pc, #436]	@ (41f10 \<OodleLZ_Decompress+0x420>)\
&#x20;  41d5c:	b63a      			@ \<UNDEFINED> instruction: 0xb63a\
&#x20;  41d5e:	4ae5      	ldr	r2, [pc, #916]	@ (420f4 \<OodleLZ_Decompress+0x604>)\
&#x20;  41d60:	ae96      	add	r6, sp, #600	@ 0x258\
&#x20;  41d62:	f6ca dab2 	bl	ff70c2ca <\_end+0xff641ca2>\
&#x20;  41d66:	dab2      	bge.n	41cce \<OodleLZ_Decompress+0x1de>\
&#x20;  41d68:	a8f2      	add	r0, sp, #968	@ 0x3c8\
&#x20;  41d6a:	0db3      	lsrs	r3, r6, #22\
&#x20;  41d6c:	f492 4315 	eors.w	r3, r2, #38144	@ 0x9500\
&#x20;  41d70:	b6ae      			@ \<UNDEFINED> instruction: 0xb6ae\
&#x20;  41d72:	f417 5a0f 	ands.w	sl, r7, #9152	@ 0x23c0\
&#x20;  41d76:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  41d78:	0dba      	lsrs	r2, r7, #22\
&#x20;  41d7a:	0f42      	lsrs	r2, r0, #29\
&#x20;  41d7c:	4562      	cmp	r2, ip\
&#x20;  41d7e:	5e50      	ldrsh	r0, [r2, r1]\
&#x20;  41d80:	4a6d      	ldr	r2, [pc, #436]	@ (41f38 \<OodleLZ_Decompress+0x448>)\
&#x20;  41d82:	b152      	cbz	r2, 41d9a \<OodleLZ_Decompress+0x2aa>\
&#x20;  41d84:	f6ca dab2 	bl	ff70c2ec <\_end+0xff641cc4>\
&#x20;  41d88:	dab2      	bge.n	41cf0 \<OodleLZ_Decompress+0x200>\
&#x20;  41d8a:	f732 68f5 			@ \<UNDEFINED> instruction: 0xf73268f5\
&#x20;  41d8e:	43ba      	bics	r2, r7\
&#x20;  41d90:	b2a5      	uxth	r5, r4\
&#x20;  41d92:	4292      	cmp	r2, r2\
&#x20;  41d94:	b2b5      	uxth	r5, r6\
&#x20;  41d96:	591f      	ldr	r7, [r3, r4]\
&#x20;  41d98:	b2b2      	uxth	r2, r6\
&#x20;  41d9a:	4af5      	ldr	r2, [pc, #980]	@ (42170 \<OodleLZ_Decompress+0x680>)\
&#x20;  41d9c:	bee6      	bkpt	0x00e6\
&#x20;  41d9e:	f437 43ba 	bics.w	r3, r7, #23808	@ 0x5d00\
&#x20;  41da2:	b4a2      	push	{r1, r5, r7}\
&#x20;  41da4:	4ae5      	ldr	r2, [pc, #916]	@ (4213c \<OodleLZ_Decompress+0x64c>)\
&#x20;  41da6:	ee9a 4562 	cdp	5, 9, cr4, cr10, cr2, {3}\
&#x20;  41daa:	5db4      	ldrb	r4, [r6, r6]\
&#x20;  41dac:	4ae5      	ldr	r2, [pc, #916]	@ (42144 \<OodleLZ_Decompress+0x654>)\
&#x20;  41dae:	bee6      	bkpt	0x00e6\
&#x20;  41db0:	932a      	str	r3, [sp, #168]	@ 0xa8\
&#x20;  41db2:	82bd      	strh	r5, [r7, #20]\
&#x20;  41db4:	4292      	cmp	r2, r2\
&#x20;  41db6:	b6bd      			@ \<UNDEFINED> instruction: 0xb6bd\
&#x20;  41db8:	f492 4562 	eors.w	r5, r2, #57856	@ 0xe200\
&#x20;  41dbc:	5db8      	ldrb	r0, [r7, r6]\
&#x20;  41dbe:	4314      	orrs	r4, r2\
&#x20;  41dc0:	baa2      	hlt	0x0022\
&#x20;  41dc2:	52f1      	strh	r1, [r6, r3]\
&#x20;  41dc4:	030c      	lsls	r4, r1, #12\
&#x20;  41dc6:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  41dc8:	93b2      	str	r3, [sp, #712]	@ 0x2c8\
&#x20;  41dca:	4562      	cmp	r2, ip\
&#x20;  41dcc:	5c56      	ldrb	r6, [r2, r1]\
&#x20;  41dce:	4702      	bx	r0\
&#x20;  41dd0:	8db2      	ldrh	r2, [r6, #44]	@ 0x2c\
&#x20;  41dd2:	f4b3 0d1a 			@ \<UNDEFINED> instruction: 0xf4b30d1a\
&#x20;  41dd6:	46fd      	mov	sp, pc\
&#x20;  41dd8:	83b2      	strh	r2, [r6, #28]\
&#x20;  41dda:	9ab3      	ldr	r2, [sp, #716]	@ 0x2cc\
&#x20;  41ddc:	0d0a      	lsrs	r2, r1, #20\
&#x20;  41dde:	46fd      	mov	sp, pc\
&#x20;  41de0:	83b2      	strh	r2, [r6, #28]\
&#x20;  41de2:	59b3      	ldr	r3, [r6, r6]\
&#x20;  41de4:	b2f3      	uxtb	r3, r6\
&#x20;  41de6:	d80b      	bhi.n	41e00 \<OodleLZ_Decompress+0x310>\
&#x20;  41de8:	47b2      			@ \<UNDEFINED> instruction: 0x47b2\
&#x20;  41dea:	9246      	str	r2, [sp, #280]	@ 0x118\
&#x20;  41dec:	824a      	strh	r2, [r1, #18]\
&#x20;  41dee:	f03a f49b 	bl	47c728 <\_end+0x3b2100>\
&#x20;  41df2:	45cd      	cmp	sp, r9\
&#x20;  41df4:	1d93      	adds	r3, r2, #6\
&#x20;  41df6:	4562      	cmp	r2, ip\
&#x20;  41df8:	5c66      	ldrb	r6, [r4, r1]\
&#x20;  41dfa:	4a6d      	ldr	r2, [pc, #436]	@ (41fb0 \<OodleLZ_Decompress+0x4c0>)\
&#x20;  41dfc:	b12e      	cbz	r6, 41e0a \<OodleLZ_Decompress+0x31a>\
&#x20;  41dfe:	4ae5      	ldr	r2, [pc, #916]	@ (42194 \<OodleLZ_Decompress+0x6a4>)\
&#x20;  41e00:	eef2 f6ca 	cdp	6, 15, cr15, cr2, cr10, {6}\
&#x20;  41e04:	dab2      	bge.n	41d6c \<OodleLZ_Decompress+0x27c>\
&#x20;  41e06:	dab4      	bge.n	41d72 \<OodleLZ_Decompress+0x282>\
&#x20;  41e08:	9cb2      	ldr	r4, [sp, #712]	@ 0x2c8\
&#x20;  41e0a:	468d      	mov	sp, r1\
&#x20;  41e0c:	1c6c      	adds	r4, r5, #1\
&#x20;  41e0e:	fb51 92b2 			@ \<UNDEFINED> instruction: 0xfb5192b2\
&#x20;  41e12:	f951 40f2 	ldr??.w	r4, [r1, r2, lsl #3]\
&#x20;  41e16:	e047      	b.n	41ea8 \<OodleLZ_Decompress+0x3b8>\
&#x20;  41e18:	f6cb f6c9 	bl	ffb0dbae <\_end+0xffa43586>\
&#x20;  41e1c:	5466      	strb	r6, [r4, r1]\
&#x20;  41e1e:	4ae5      	ldr	r2, [pc, #916]	@ (421b4 \<OodleLZ_Decompress+0x6c4>)\
&#x20;  41e20:	ee9a 4562 	cdp	5, 9, cr4, cr10, cr2, {3}\
&#x20;  41e24:	5c78      	ldrb	r0, [r7, r1]\
&#x20;  41e26:	fa62 93a2 			@ \<UNDEFINED> instruction: 0xfa6293a2\
&#x20;  41e2a:	f6ca dab2 	bl	ff70c392 <\_end+0xff641d6a>\
&#x20;  41e2e:	dab0      	bge.n	41d92 \<OodleLZ_Decompress+0x2a2>\
&#x20;  41e30:	f4f2 f522 	bl	ff934878 <\_end+0xff86a250>\
&#x20;  41e34:	f4b6 9eb2 	b.w	ff4f8b9c <\_end+0xff42e574>\
&#x20;  41e38:	0db6      	lsrs	r6, r6, #22\
&#x20;  41e3a:	f4f2 4562 			@ \<UNDEFINED> instruction: 0xf4f24562\
&#x20;  41e3e:	5c70      	ldrb	r0, [r6, r1]\
&#x20;  41e40:	f492 932a 	b.w	ff0d4498 <\_end+0xff009e70>\
&#x20;  41e44:	4562      	cmp	r2, ip\
&#x20;  41e46:	5c76      	ldrb	r6, [r6, r1]\
&#x20;  41e48:	92b3      	str	r2, [sp, #716]	@ 0x2cc\
&#x20;  41e4a:	d052      	beq.n	41ef2 \<OodleLZ_Decompress+0x402>\
&#x20;  41e4c:	1206      	asrs	r6, r0, #8\
&#x20;  41e4e:	40fd      	lsrs	r5, r7\
&#x20;  41e50:	b3bf      	cbz	r7, 41ec2 \<OodleLZ_Decompress+0x3d2>\
&#x20;  41e52:	4bd2      	ldr	r3, [pc, #840]	@ (4219c \<OodleLZ_Decompress+0x6ac>)\
&#x20;  41e54:	b85d      			@ \<UNDEFINED> instruction: 0xb85d\
&#x20;  41e56:	40fe      	lsrs	r6, r7\
&#x20;  41e58:	b0a8      	sub	sp, #160	@ 0xa0\
&#x20;  41e5a:	4478      	add	r0, pc\
&#x20;  41e5c:	831f      	strh	r7, [r3, #24]\
&#x20;  41e5e:	407e      	eors	r6, r7\
&#x20;  41e60:	b078      	add	sp, #480	@ 0x1e0\
&#x20;  41e62:	4ae5      	ldr	r2, [pc, #916]	@ (421f8 \<OodleLZ_GetAllChunksCompressor+0x8>)\
&#x20;  41e64:	bee2      	bkpt	0x00e2\
&#x20;  41e66:	f4b4 9cb2 	b.w	ff4f67ce <\_end+0xff42c1a6>\
&#x20;  41e6a:	0d0a      	lsrs	r2, r1, #20\
&#x20;  41e6c:	42fd      	cmn	r5, r7\
&#x20;  41e6e:	824d      	strh	r5, [r1, #18]\
&#x20;  41e70:	4ae5      	ldr	r2, [pc, #916]	@ (42208 \<OodleLZ_GetAllChunksCompressor+0x18>)\
&#x20;  41e72:	8ef6      	ldrh	r6, [r6, #54]	@ 0x36\
&#x20;  41e74:	d212      	bcs.n	41e9c \<OodleLZ_Decompress+0x3ac>\
&#x20;  41e76:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  41e78:	d291      	bcs.n	41d9e \<OodleLZ_Decompress+0x2ae>\
&#x20;  41e7a:	9cb2      	ldr	r4, [sp, #712]	@ 0x2c8\
&#x20;  41e7c:	5b76      	ldrh	r6, [r6, r5]\
&#x20;  41e7e:	93ba      	str	r3, [sp, #744]	@ 0x2e8\
&#x20;  41e80:	591a      	ldr	r2, [r3, r4]\
&#x20;  41e82:	b0b7      	sub	sp, #220	@ 0xdc\
&#x20;  41e84:	d012      	beq.n	41eac \<OodleLZ_Decompress+0x3bc>\
&#x20;  41e86:	43b6      	bics	r6, r6\
&#x20;  41e88:	b32a      	cbz	r2, 41ed6 \<OodleLZ_Decompress+0x3e6>\
&#x20;  41e8a:	5b76      	ldrh	r6, [r6, r5]\
&#x20;  41e8c:	eaa0 5b76 			@ \<UNDEFINED> instruction: 0xeaa05b76\
&#x20;  41e90:	a0a6      	add	r0, pc, #664	@ (adr r0, 4212c \<OodleLZ_Decompress+0x63c>)\
&#x20;  41e92:	4ae5      	ldr	r2, [pc, #916]	@ (42228 \<OodleLZ_GetAllChunksCompressor+0x38>)\
&#x20;  41e94:	aeee      	add	r6, sp, #952	@ 0x3b8\
&#x20;  41e96:	0d0a      	lsrs	r2, r1, #20\
&#x20;  41e98:	42dd      	cmn	r5, r3\
&#x20;  41e9a:	f3f2 99b3 	b.w	c34204 <\_end+0xb69bdc>\
&#x20;  41e9e:	d253      	bcs.n	41f48 \<OodleLZ_Decompress+0x458>\
&#x20;  41ea0:	58fd      	ldr	r5, [r7, r3]\
&#x20;  41ea2:	c351      	stmia	r3!, {r0, r4, r6}\
&#x20;  41ea4:	d2d3      	bcs.n	41e4e \<OodleLZ_Decompress+0x35e>\
&#x20;  41ea6:	43b6      	bics	r6, r6\
&#x20;  41ea8:	b3a2      	cbz	r2, 41f14 \<OodleLZ_Decompress+0x424>\
&#x20;  41eaa:	4bf3      	ldr	r3, [pc, #972]	@ (42278 \<OodleLZ_GetAllChunksCompressor+0x88>)\
&#x20;  41eac:	b87d      			@ \<UNDEFINED> instruction: 0xb87d\
&#x20;  41eae:	0d1a      	lsrs	r2, r3, #20\
&#x20;  41eb0:	5b76      	ldrh	r6, [r6, r5]\
&#x20;  41eb2:	b2b4      	uxth	r4, r6\
&#x20;  41eb4:	4ae5      	ldr	r2, [pc, #916]	@ (4224c \<OodleLZ_GetAllChunksCompressor+0x5c>)\
&#x20;  41eb6:	bef6      	bkpt	0x00f6\
&#x20;  41eb8:	4ae5      	ldr	r2, [pc, #916]	@ (42250 \<OodleLZ_GetAllChunksCompressor+0x60>)\
&#x20;  41eba:	aee2      	add	r6, sp, #904	@ 0x388\
&#x20;  41ebc:	f03a 68c3 	bics.w	r8, sl, #102236160	@ 0x6180000\
&#x20;  41ec0:	db8a      	blt.n	41dd8 \<OodleLZ_Decompress+0x2e8>\
&#x20;  41ec2:	42fd      	cmn	r5, r7\
&#x20;  41ec4:	bab2      	hlt	0x0032\
&#x20;  41ec6:	4af5      	ldr	r2, [pc, #980]	@ (4229c \<OodleLZ_GetAllChunksCompressor+0xac>)\
&#x20;  41ec8:	fee6 9ab0 	mcr2	10, 7, r9, cr6, cr0, {5}	@ \<UNPREDICTABLE>\
&#x20;  41ecc:	6fdd      	ldr	r5, [r3, #124]	@ 0x7c\
&#x20;  41ece:	fa18 4ae5 			@ \<UNDEFINED> instruction: 0xfa184ae5\
&#x20;  41ed2:	def6      	udf	#246	@ 0xf6\
&#x20;  41ed4:	f6ca dab2 	bl	ff70c43c <\_end+0xff641e14>\
&#x20;  41ed8:	4af5      	ldr	r2, [pc, #980]	@ (422b0 \<OodleLZ_GetAllChunksCompressor+0xc0>)\
&#x20;  41eda:	beee      	bkpt	0x00ee\
&#x20;  41edc:	4ae5      	ldr	r2, [pc, #916]	@ (42274 \<OodleLZ_GetAllChunksCompressor+0x84>)\
&#x20;  41ede:	be8e      	bkpt	0x008e\
&#x20;  41ee0:	f732 4032 			@ \<UNDEFINED> instruction: 0xf7324032\
&#x20;  41ee4:	321d      	adds	r2, #29\
&#x20;  41ee6:	4ae5      	ldr	r2, [pc, #916]	@ (4227c \<OodleLZ_GetAllChunksCompressor+0x8c>)\
&#x20;  41ee8:	beee      	bkpt	0x00ee\
&#x20;  41eea:	dab7      	bge.n	41e5c \<OodleLZ_Decompress+0x36c>\
&#x20;  41eec:	03d7      	lsls	r7, r2, #15\
&#x20;  41eee:	5bdf      	ldrh	r7, [r3, r7]\
&#x20;  41ef0:	34b0      	adds	r4, #176	@ 0xb0\
&#x20;  41ef2:	fb0f 92b3 			@ \<UNDEFINED> instruction: 0xfb0f92b3\
&#x20;  41ef6:	f90f 40f2 	vst4.\<illegal width 64>	{d4-d7}, [pc :256], r2\
&#x20;  41efa:	d084      	beq.n	41e06 \<OodleLZ_Decompress+0x316>\
&#x20;  41efc:	f6cb f6c9 	bl	ffb0dc92 <\_end+0xffa4366a>\
&#x20;  41f00:	f51a 4ae5 	adds.w	sl, sl, #29312	@ 0x7280\
&#x20;  41f04:	fee6 02b0 	mcr2	2, 7, r0, cr6, cr0, {5}\
&#x20;  41f08:	023a      	lsls	r2, r7, #8\
&#x20;  41f0a:	4ae5      	ldr	r2, [pc, #916]	@ (422a0 \<OodleLZ_GetAllChunksCompressor+0xb0>)\
&#x20;  41f0c:	be8e      	bkpt	0x008e\
&#x20;  41f0e:	59bb      	ldr	r3, [r7, r6]\
&#x20;  41f10:	b3ba      	cbz	r2, 41f82 \<OodleLZ_Decompress+0x492>\
&#x20;  41f12:	4ae5      	ldr	r2, [pc, #916]	@ (422a8 \<OodleLZ_GetAllChunksCompressor+0xb8>)\
&#x20;  41f14:	8efe      	ldrh	r6, [r7, #54]	@ 0x36\
&#x20;  41f16:	5912      	ldr	r2, [r2, r4]\
&#x20;  41f18:	b2ba      	uxth	r2, r7\
&#x20;  41f1a:	a928      	add	r1, sp, #160	@ 0xa0\
&#x20;  41f1c:	5b7f      	ldrh	r7, [r7, r5]\
&#x20;  41f1e:	80b2      	strh	r2, [r6, #4]\
&#x20;  41f20:	f481 5b7f 	eor.w	fp, r1, #16320	@ 0x3fc0\
&#x20;  41f24:	a2b0      	add	r2, pc, #704	@ (adr r2, 421e8 \<OodleLZ_Decompress+0x6f8>)\
&#x20;  41f26:	4315      	orrs	r5, r2\
&#x20;  41f28:	b38a      	cbz	r2, 41f8e \<OodleLZ_Decompress+0x49e>\
&#x20;  41f2a:	da0a      	bge.n	41f42 \<OodleLZ_Decompress+0x452>\
&#x20;  41f2c:	22b6      	movs	r2, #182	@ 0xb6\
&#x20;  41f2e:	da4a      	bge.n	41fc6 \<OodleLZ_Decompress+0x4d6>\
&#x20;  41f30:	22b7      	movs	r2, #183	@ 0xb7\
&#x20;  41f32:	db8a      	blt.n	41e4a \<OodleLZ_Decompress+0x35a>\
&#x20;  41f34:	4ae5      	ldr	r2, [pc, #916]	@ (422cc \<OodleLZ_GetAllChunksCompressor+0xdc>)\
&#x20;  41f36:	9efa      	ldr	r6, [sp, #1000]	@ 0x3e8\
&#x20;  41f38:	22b4      	movs	r2, #180	@ 0xb4\
&#x20;  41f3a:	4ae5      	ldr	r2, [pc, #916]	@ (422d0 \<OodleLZ_GetAllChunksCompressor+0xe0>)\
&#x20;  41f3c:	beea      	bkpt	0x00ea\
&#x20;  41f3e:	22b5      	movs	r2, #181	@ 0xb5\
&#x20;  41f40:	f492 f486 	bl	ff8d4850 <\_end+0xff80a228>\
&#x20;  41f44:	4562      	cmp	r2, ip\
&#x20;  41f46:	5c20      	ldrb	r0, [r4, r0]\
&#x20;  41f48:	02ba      	lsls	r2, r7, #10\
&#x20;  41f4a:	9ab2      	ldr	r2, [sp, #712]	@ 0x2c8\
&#x20;  41f4c:	42b2      	cmp	r2, r6\
&#x20;  41f4e:	3211      	adds	r2, #17\
&#x20;  41f50:	4ae5      	ldr	r2, [pc, #916]	@ (422e8 \<OodleLZ_GetAllChunksCompressor+0xf8>)\
&#x20;  41f52:	be8a      	bkpt	0x008a\
&#x20;  41f54:	9ab2      	ldr	r2, [sp, #712]	@ 0x2c8\
&#x20;  41f56:	42b2      	cmp	r2, r6\
&#x20;  41f58:	323f      	adds	r2, #63	@ 0x3f\
&#x20;  41f5a:	f494 4ae5 	eors.w	sl, r4, #29312	@ 0x7280\
&#x20;  41f5e:	ae86      	add	r6, sp, #536	@ 0x218\
&#x20;  41f60:	f6b4 db4a 	bl	ff6f65f8 <\_end+0xff62bfd0>\
&#x20;  41f64:	4ae5      	ldr	r2, [pc, #916]	@ (422fc \<OodleLZ_GetAllChunksCompressor+0x10c>)\
&#x20;  41f66:	eef6 f63a 	mrc	6, 7, APSR_nzcv, cr6, cr10, {1}\
&#x20;  41f6a:	9ab2      	ldr	r2, [sp, #712]	@ 0x2c8\
&#x20;  41f6c:	4ae5      	ldr	r2, [pc, #916]	@ (42304 \<OodleLZ_GetAllChunksCompressor+0x114>)\
&#x20;  41f6e:	bee2      	bkpt	0x00e2\
&#x20;  41f70:	62a1      	str	r1, [r4, #40]	@ 0x28\
&#x20;  41f72:	0236      	lsls	r6, r6, #8\
&#x20;  41f74:	a9c2      	add	r1, sp, #776	@ 0x308\
&#x20;  41f76:	4ae5      	ldr	r2, [pc, #916]	@ (4230c \<OodleLZ_GetAllChunksCompressor+0x11c>)\
&#x20;  41f78:	ae8e      	add	r6, sp, #568	@ 0x238\
&#x20;  41f7a:	db4e      	blt.n	4201a \<OodleLZ_Decompress+0x52a>\
&#x20;  41f7c:	f4e0 5b7f 			@ \<UNDEFINED> instruction: 0xf4e05b7f\
&#x20;  41f80:	a2b2      	add	r2, pc, #712	@ (adr r2, 4224c \<OodleLZ_GetAllChunksCompressor+0x5c>)\
&#x20;  41f82:	f4eb d88a 	bl	ff52d09a <\_end+0xff462a72>\
&#x20;  41f86:	f4f9 4a7f 			@ \<UNDEFINED> instruction: 0xf4f94a7f\
&#x20;  41f8a:	32ba      	adds	r2, #186	@ 0xba\
&#x20;  41f8c:	f512 02b6 	adds.w	r2, r2, #5963776	@ 0x5b0000\
&#x20;  41f90:	9ab3      	ldr	r2, [sp, #716]	@ 0x2cc\
&#x20;  41f92:	4ae5      	ldr	r2, [pc, #916]	@ (42328 \<OodleLZ_GetAllChunksCompressor+0x138>)\
&#x20;  41f94:	bee2      	bkpt	0x00e2\
&#x20;  41f96:	42b2      	cmp	r2, r6\
&#x20;  41f98:	3236      	adds	r2, #54	@ 0x36\
&#x20;  41f9a:	4ae5      	ldr	r2, [pc, #916]	@ (42330 \<OodleLZ_GetAllChunksCompressor+0x140>)\
&#x20;  41f9c:	fee6 f034 	mcr2	0, 7, pc, cr6, cr4, {1}	@ \<UNPREDICTABLE>\
&#x20;  41fa0:	692e      	ldr	r6, [r5, #16]\
&#x20;  41fa2:	5232      	strh	r2, [r6, r0]\
&#x20;  41fa4:	f4b4 d852 	bl	ff4f604c <\_end+0xff42ba24>\
&#x20;  41fa8:	9ab2      	ldr	r2, [sp, #712]	@ 0x2c8\
&#x20;  41faa:	63cc      	str	r4, [r1, #60]	@ 0x3c\
&#x20;  41fac:	5231      	strh	r1, [r6, r0]\
&#x20;  41fae:	4ae5      	ldr	r2, [pc, #916]	@ (42344 \<OodleLZ_GetAllChunksCompressor+0x154>)\
&#x20;  41fb0:	def6      	udf	#246	@ 0xf6\
&#x20;  41fb2:	4ae5      	ldr	r2, [pc, #916]	@ (42348 \<OodleLZ_GetAllChunksCompressor+0x158>)\
&#x20;  41fb4:	be8e      	bkpt	0x008e\
&#x20;  41fb6:	f732 68f6 			@ \<UNDEFINED> instruction: 0xf73268f6\
&#x20;  41fba:	023a      	lsls	r2, r7, #8\
&#x20;  41fbc:	4ae5      	ldr	r2, [pc, #916]	@ (42354 \<OodleLZ_GetAllChunksCompressor+0x164>)\
&#x20;  41fbe:	8efe      	ldrh	r6, [r7, #54]	@ 0x36\
&#x20;  41fc0:	5912      	ldr	r2, [r2, r4]\
&#x20;  41fc2:	b2ba      	uxth	r2, r7\
&#x20;  41fc4:	59bb      	ldr	r3, [r7, r6]\
&#x20;  41fc6:	b3ba      	cbz	r2, 42038 \<OodleLZ_Decompress+0x548>\
&#x20;  41fc8:	a928      	add	r1, sp, #160	@ 0xa0\
&#x20;  41fca:	5b7f      	ldrh	r7, [r7, r5]\
&#x20;  41fcc:	80b2      	strh	r2, [r6, #4]\
&#x20;  41fce:	f481 5b7f 	eor.w	fp, r1, #16320	@ 0x3fc0\
&#x20;  41fd2:	a2b0      	add	r2, pc, #704	@ (adr r2, 42294 \<OodleLZ_GetAllChunksCompressor+0xa4>)\
&#x20;  41fd4:	4315      	orrs	r5, r2\
&#x20;  41fd6:	b38a      	cbz	r2, 4203c \<OodleLZ_Decompress+0x54c>\
&#x20;  41fd8:	da0a      	bge.n	41ff0 \<OodleLZ_Decompress+0x500>\
&#x20;  41fda:	22b6      	movs	r2, #182	@ 0xb6\
&#x20;  41fdc:	da4a      	bge.n	42074 \<OodleLZ_Decompress+0x584>\
&#x20;  41fde:	22b7      	movs	r2, #183	@ 0xb7\
&#x20;  41fe0:	db8a      	blt.n	41ef8 \<OodleLZ_Decompress+0x408>\
&#x20;  41fe2:	4ae5      	ldr	r2, [pc, #916]	@ (42378 \<OodleLZ_GetAllChunksCompressor+0x188>)\
&#x20;  41fe4:	9efa      	ldr	r6, [sp, #1000]	@ 0x3e8\
&#x20;  41fe6:	22b4      	movs	r2, #180	@ 0xb4\
&#x20;  41fe8:	4ae5      	ldr	r2, [pc, #916]	@ (42380 \<OodleLZ_GetAllChunksCompressor+0x190>)\
&#x20;  41fea:	beea      	bkpt	0x00ea\
&#x20;  41fec:	22b5      	movs	r2, #181	@ 0xb5\
&#x20;  41fee:	f492 f486 	bl	ff8d48fe <\_end+0xff80a2d6>\
&#x20;  41ff2:	4562      	cmp	r2, ip\
&#x20;  41ff4:	5c8e      	ldrb	r6, [r1, r2]\
&#x20;  41ff6:	02ba      	lsls	r2, r7, #10\
&#x20;  41ff8:	9ab2      	ldr	r2, [sp, #712]	@ 0x2c8\
&#x20;  41ffa:	62fe      	str	r6, [r7, #44]	@ 0x2c\
&#x20;  41ffc:	4ae5      	ldr	r2, [pc, #916]	@ (42394 \<OodleLZ_GetAllChunksCompressor+0x1a4>)\
&#x20;  41ffe:	be8a      	bkpt	0x008a\
&#x20;  42000:	0172      	lsls	r2, r6, #5\
&#x20;  42002:	f494 4ae5 	eors.w	sl, r4, #29312	@ 0x7280\
&#x20;  42006:	ae86      	add	r6, sp, #536	@ 0x218\
&#x20;  42008:	f6b4 db4a 	bl	ff6f66a0 <\_end+0xff62c078>\
&#x20;  4200c:	4ae5      	ldr	r2, [pc, #916]	@ (423a4 \<OodleLZ_GetAllChunksCompressor+0x1b4>)\
&#x20;  4200e:	fee2 f63a 	mcr2	6, 7, pc, cr2, cr10, {1}	@ \<UNPREDICTABLE>\
&#x20;  42012:	0322      	lsls	r2, r4, #12\
&#x20;  42014:	0236      	lsls	r6, r6, #8\
&#x20;  42016:	4ae5      	ldr	r2, [pc, #916]	@ (423ac \<OodleLZ_GetAllChunksCompressor+0x1bc>)\
&#x20;  42018:	bef6      	bkpt	0x00f6\
&#x20;  4201a:	f4e0 4ae5 			@ \<UNDEFINED> instruction: 0xf4e04ae5\
&#x20;  4201e:	ae8e      	add	r6, sp, #568	@ 0x238\
&#x20;  42020:	f4f9 a882 	bcc.w	3b128 <\_ZdaPv+0x2d8c>\
&#x20;  42024:	db4f      	blt.n	420c6 \<OodleLZ_Decompress+0x5d6>\
&#x20;  42026:	5b7f      	ldrh	r7, [r7, r5]\
&#x20;  42028:	a2b2      	add	r2, pc, #712	@ (adr r2, 422f4 \<OodleLZ_GetAllChunksCompressor+0x104>)\
&#x20;  4202a:	f4eb d88a 	bl	ff52d142 <\_end+0xff462b1a>\
&#x20;  4202e:	4a7f      	ldr	r2, [pc, #508]	@ (4222c \<OodleLZ_GetAllChunksCompressor+0x3c>)\
&#x20;  42030:	32ba      	adds	r2, #186	@ 0xba\
&#x20;  42032:	f51a 02b6 	adds.w	r2, sl, #5963776	@ 0x5b0000\
&#x20;  42036:	9ab3      	ldr	r2, [sp, #716]	@ 0x2cc\
&#x20;  42038:	6281      	str	r1, [r0, #40]	@ 0x28\
&#x20;  4203a:	f014 4ae5 	ands.w	sl, r4, #1920991232	@ 0x72800000\
&#x20;  4203e:	fee6 6905 			@ \<UNDEFINED> instruction: 0xfee66905\
&#x20;  42042:	5282      	strh	r2, [r0, r2]\
&#x20;  42044:	f487 4562 	eor.w	r5, r7, #57856	@ 0xe200\
&#x20;  42048:	5f1e      	ldrsh	r6, [r3, r4]\
&#x20;  4204a:	fafa f6ca 			@ \<UNDEFINED> instruction: 0xfafaf6ca\
&#x20;  4204e:	dab2      	bge.n	41fb6 \<OodleLZ_Decompress+0x4c6>\
&#x20;  42050:	dab4      	bge.n	41fbc \<OodleLZ_Decompress+0x4cc>\
&#x20;  42052:	038c      	lsls	r4, r1, #14\
&#x20;  42054:	fbf4 92b2 			@ \<UNDEFINED> instruction: 0xfbf492b2\
&#x20;  42058:	f9f4 46fd 	ldr??.w	r4, [r4, #1789]	@ 0x6fd\
&#x20;  4205c:	d074      	beq.n	42148 \<OodleLZ_Decompress+0x658>\
&#x20;  4205e:	f6cb f6c9 	bl	ffb0ddf4 <\_end+0xffa437cc>\
&#x20;  42062:	f502 4562 	add.w	r5, r2, #57856	@ 0xe200\
&#x20;  42066:	5f10      	ldrsh	r0, [r2, r4]\
&#x20;  42068:	4ae5      	ldr	r2, [pc, #916]	@ (42400 \<OodleLZ_GetFirstChunkCompressor+0x14>)\
&#x20;  4206a:	fee6 f49c 	mcr2	4, 7, pc, cr6, cr12, {4}	@ \<UNPREDICTABLE>\
&#x20;  4206e:	d852      	bhi.n	42116 \<OodleLZ_Decompress+0x626>\
&#x20;  42070:	0b6a      	lsrs	r2, r5, #13\
&#x20;  42072:	5292      	strh	r2, [r2, r2]\
&#x20;  42074:	4562      	cmp	r2, ip\
&#x20;  42076:	5f26      	ldrsh	r6, [r4, r4]\
&#x20;  42078:	faf2 f6ca 			@ \<UNDEFINED> instruction: 0xfaf2f6ca\
&#x20;  4207c:	dab2      	bge.n	41fe4 \<OodleLZ_Decompress+0x4f4>\
&#x20;  4207e:	dab4      	bge.n	41fea \<OodleLZ_Decompress+0x4fa>\
&#x20;  42080:	038c      	lsls	r4, r1, #14\
&#x20;  42082:	fb8d 92b2 			@ \<UNDEFINED> instruction: 0xfb8d92b2\
&#x20;  42086:	f98d 40f2 	vst1.8			@ \<UNDEFINED> instruction: 0xf98d40f2\
&#x20;  4208a:	d0fb      	beq.n	42084 \<OodleLZ_Decompress+0x594>\
&#x20;  4208c:	f6cb f6c9 	bl	ffb0de22 <\_end+0xffa437fa>\
&#x20;  42090:	f502 4562 	add.w	r5, r2, #57856	@ 0xe200\
&#x20;  42094:	5f3e      	ldrsh	r6, [r7, r4]\
&#x20;  42096:	f494 4ae5 	eors.w	sl, r4, #29312	@ 0x7280\
&#x20;  4209a:	fee6 d852 	mcr2	8, 7, sp, cr6, cr2, {2}\
&#x20;  4209e:	0b92      	lsrs	r2, r2, #14\
&#x20;  420a0:	52bb      	strh	r3, [r7, r2]\
&#x20;  420a2:	4ae5      	ldr	r2, [pc, #916]	@ (42438 \<OodleLZ_GetFirstChunkCompressor+0x4c>)\
&#x20;  420a4:	fee6 d852 	mcr2	8, 7, sp, cr6, cr2, {2}\
&#x20;  420a8:	039a      	lsls	r2, r3, #14\
&#x20;  420aa:	fa85 f6ca 			@ \<UNDEFINED> instruction: 0xfa85f6ca\
&#x20;  420ae:	dab2      	bge.n	42016 \<OodleLZ_Decompress+0x526>\
&#x20;  420b0:	dab3      	bge.n	4201a \<OodleLZ_Decompress+0x52a>\
&#x20;  420b2:	f492 f53a 	bl	ff8d4b2a <\_end+0xff80a502>\
&#x20;  420b6:	4ae5      	ldr	r2, [pc, #916]	@ (4244c \<OodleLZ_GetFirstChunkCompressor+0x60>)\
&#x20;  420b8:	fee2 4ae5 			@ \<UNDEFINED> instruction: 0xfee24ae5\
&#x20;  420bc:	eef2 f014 	mrc	0, 7, APSR_nzcv, cr2, cr4, {0}\
&#x20;  420c0:	468d      	mov	sp, r1\
&#x20;  420c2:	1cf0      	adds	r0, r6, #3\
&#x20;  420c4:	f402 4562 	and.w	r5, r2, #57856	@ 0xe200\
&#x20;  420c8:	5fde      	ldrsh	r6, [r3, r7]\
&#x20;  420ca:	fa82 f6ca 			@ \<UNDEFINED> instruction: 0xfa82f6ca\
&#x20;  420ce:	dab2      	bge.n	42036 \<OodleLZ_Decompress+0x546>\
&#x20;  420d0:	dab4      	bge.n	4203c \<OodleLZ_Decompress+0x54c>\
&#x20;  420d2:	9cb2      	ldr	r4, [sp, #712]	@ 0x2c8\
&#x20;  420d4:	468d      	mov	sp, r1\
&#x20;  420d6:	1fcb      	subs	r3, r1, #7\
&#x20;  420d8:	fb9f f99c 			@ \<UNDEFINED> instruction: 0xfb9ff99c\
&#x20;  420dc:	f6cb f6c9 	bl	ffb0de72 <\_end+0xffa4384a>\
&#x20;  420e0:	5bdf      	ldrh	r7, [r3, r7]\
&#x20;  420e2:	36b0      	adds	r6, #176	@ 0xb0\
&#x20;  420e4:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  420e6:	40f2      	lsrs	r2, r6\
&#x20;  420e8:	d0d3      	beq.n	42092 \<OodleLZ_Decompress+0x5a2>\
&#x20;  420ea:	f502 02b0 	add.w	r2, r2, #5767168	@ 0x580000\
&#x20;  420ee:	57de      	ldrsb	r6, [r3, r7]\
&#x20;  420f0:	4562      	cmp	r2, ip\
&#x20;  420f2:	5fe4      	ldrsh	r4, [r4, r7]\
&#x20;  420f4:	fa86 f6ca 			@ \<UNDEFINED> instruction: 0xfa86f6ca\
&#x20;  420f8:	dab2      	bge.n	42060 \<OodleLZ_Decompress+0x570>\
&#x20;  420fa:	dab4      	bge.n	42066 \<OodleLZ_Decompress+0x576>\
&#x20;  420fc:	9cb2      	ldr	r4, [sp, #712]	@ 0x2c8\
&#x20;  420fe:	468d      	mov	sp, r1\
&#x20;  42100:	1fd6      	subs	r6, r2, #7\
&#x20;  42102:	fb80 92b2 			@ \<UNDEFINED> instruction: 0xfb8092b2\
&#x20;  42106:	f980 40f2 	vst1.8			@ \<UNDEFINED> instruction: 0xf98040f2\
&#x20;  4210a:	e015      	b.n	42138 \<OodleLZ_Decompress+0x648>\
&#x20;  4210c:	f6cb f6c9 	bl	ffb0dea2 <\_end+0xffa4387a>\
&#x20;  42110:	57e8      	ldrsb	r0, [r5, r7]\
&#x20;  42112:	6c4c      	ldr	r4, [r1, #68]	@ 0x44\
&#x20;  42114:	0db2      	lsrs	r2, r6, #22\
&#x20;  42116:	0db2      	lsrs	r2, r6, #22\
&#x20;  42118:	0db2      	lsrs	r2, r6, #22\
&#x20;  4211a:	0db2      	lsrs	r2, r6, #22\
&#x20;  4211c:	0db2      	lsrs	r2, r6, #22\
&#x20;  4211e:	0db2      	lsrs	r2, r6, #22\
&#x20;  42120:	4d4d      	ldr	r5, [pc, #308]	@ (42258 \<OodleLZ_GetAllChunksCompressor+0x68>)\
&#x20;  42122:	4d4d      	ldr	r5, [pc, #308]	@ (42258 \<OodleLZ_GetAllChunksCompressor+0x68>)\
&#x20;  42124:	4d4d      	ldr	r5, [pc, #308]	@ (4225c \<OodleLZ_GetAllChunksCompressor+0x6c>)\
&#x20;  42126:	4d4d      	ldr	r5, [pc, #308]	@ (4225c \<OodleLZ_GetAllChunksCompressor+0x6c>)\
&#x20;  42128:	b2b2      	uxth	r2, r6\
&#x20;  4212a:	b2b2      	uxth	r2, r6\
&#x20;  4212c:	b2b2      	uxth	r2, r6\
&#x20;  4212e:	b2b2      	uxth	r2, r6\
&#x20;  42130:	eff4 b2ba 	vrshr.s64	d27, d26, #12\
&#x20;  42134:	ec84 b2ba 	sfm	f3, 1, [r4], {186}	@ 0xba\
&#x20;  42138:	aec4      	add	r6, sp, #784	@ 0x310\
&#x20;  4213a:	b2b5      	uxth	r5, r6\
&#x20;  4213c:	ef66 b2ba 	vqsub.s32	d27, d22, d26\
&#x20;  42140:	a44a      	add	r4, pc, #296	@ (adr r4, 4226c \<OodleLZ_GetAllChunksCompressor+0x7c>)\
&#x20;  42142:	b2b5      	uxth	r5, r6\
&#x20;  42144:	ae7d      	add	r6, sp, #500	@ 0x1f4\
&#x20;  42146:	b2b5      	uxth	r5, r6\
&#x20;  42148:	a7de      	add	r7, pc, #888	@ (adr r7, 424c4 \<OodleLZ_GetChunkCompressor+0x4c>)\
&#x20;  4214a:	b2b5      	uxth	r5, r6\
&#x20;  4214c:	a828      	add	r0, sp, #160	@ 0xa0\
&#x20;  4214e:	b2b5      	uxth	r5, r6\
&#x20;  42150:	aebb      	add	r6, sp, #748	@ 0x2ec\
&#x20;  42152:	b2b5      	uxth	r5, r6\
&#x20;  42154:	ee56 b2ba 	mrc	2, 2, fp, cr6, cr10, {5}\
&#x20;  42158:	ee20 b2ba 	mcr	2, 1, fp, cr0, cr10, {5}\
&#x20;  4215c:	a706      	add	r7, pc, #24	@ (adr r7, 42178 \<OodleLZ_Decompress+0x688>)\
&#x20;  4215e:	b2b5      	uxth	r5, r6\
&#x20;  42160:	af28      	add	r7, sp, #160	@ 0xa0\
&#x20;  42162:	b2b5      	uxth	r5, r6\
&#x20;  42164:	e90e b2ba 	stmdb	lr, {r1, r3, r4, r5, r7, r9, ip, sp, pc}\
&#x20;  42168:	e9b8 b2ba 			@ \<UNDEFINED> instruction: 0xe9b8b2ba\
&#x20;  4216c:	ea56 b2ba 			@ \<UNDEFINED> instruction: 0xea56b2ba\
&#x20;  42170:	a0be      	add	r0, pc, #760	@ (adr r0, 4246c \<OodleLZ_GetFirstChunkCompressor+0x80>)\
&#x20;  42172:	b2b5      	uxth	r5, r6\
&#x20;  42174:	a889      	add	r0, sp, #548	@ 0x224\
&#x20;  42176:	b2b5      	uxth	r5, r6\
&#x20;  42178:	e8ee b2ba 	strd	fp, r2, [lr], #744	@ 0x2e8\
&#x20;  4217c:	ea04 b2ba 			@ \<UNDEFINED> instruction: 0xea04b2ba\
&#x20;  42180:	a36c      	add	r3, pc, #432	@ (adr r3, 42334 \<OodleLZ_GetAllChunksCompressor+0x144>)\
&#x20;  42182:	b2b5      	uxth	r5, r6\
&#x20;  42184:	a828      	add	r0, sp, #160	@ 0xa0\
&#x20;  42186:	b2b5      	uxth	r5, r6\
&#x20;  42188:	ea3e b2ba 			@ \<UNDEFINED> instruction: 0xea3eb2ba\
&#x20;  4218c:	ead6 b2ba 			@ \<UNDEFINED> instruction: 0xead6b2ba\
&#x20;  42190:	a33c      	add	r3, pc, #240	@ (adr r3, 42284 \<OodleLZ_GetAllChunksCompressor+0x94>)\
&#x20;  42192:	b2b5      	uxth	r5, r6\
&#x20;  42194:	a82d      	add	r0, sp, #180	@ 0xb4\
&#x20;  42196:	b2b5      	uxth	r5, r6\
&#x20;  42198:	e99c b2ba 			@ \<UNDEFINED> instruction: 0xe99cb2ba\
&#x20;  4219c:	a6e0      	add	r6, pc, #896	@ (adr r6, 42520 \<OodleLZ_GetCompressedStepForRawStep+0x1c>)\
&#x20;  4219e:	b2b5      	uxth	r5, r6\
&#x20;  421a0:	a907      	add	r1, sp, #28\
&#x20;  421a2:	b2b5      	uxth	r5, r6\
&#x20;  421a4:	eebc b2ba 	mrc	2, 5, fp, cr12, cr10, {5}\
&#x20;  421a8:	a780      	add	r7, pc, #512	@ (adr r7, 423ac \<OodleLZ_GetAllChunksCompressor+0x1bc>)\
&#x20;  421aa:	b2b5      	uxth	r5, r6\
&#x20;  421ac:	ae98      	add	r6, sp, #608	@ 0x260\
&#x20;  421ae:	b2b5      	uxth	r5, r6\
&#x20;  421b0:	eeda b2ba 	mrc	2, 6, fp, cr10, cr10, {5}\
&#x20;  421b4:	a73a      	add	r7, pc, #232	@ (adr r7, 422a0 \<OodleLZ_GetAllChunksCompressor+0xb0>)\
&#x20;  421b6:	b2b5      	uxth	r5, r6\
&#x20;  421b8:	a977      	add	r1, sp, #476	@ 0x1dc\
&#x20;  421ba:	b2b5      	uxth	r5, r6\
&#x20;  421bc:	ef30 b2ba 	vqsub.s64	d11, d16, d26\
&#x20;  421c0:	a414      	add	r4, pc, #80	@ (adr r4, 42214 \<OodleLZ_GetAllChunksCompressor+0x24>)\
&#x20;  421c2:	b2b5      	uxth	r5, r6\
&#x20;  421c4:	aef8      	add	r6, sp, #992	@ 0x3e0\
&#x20;  421c6:	b2b5      	uxth	r5, r6\
&#x20;  421c8:	ea88 b2ba 			@ \<UNDEFINED> instruction: 0xea88b2ba\
&#x20;  421cc:	a3ec      	add	r3, pc, #944	@ (adr r3, 42580 \<OodleLZ_GetCompressedStepForRawStep+0x7c>)\
&#x20;  421ce:	b2b5      	uxth	r5, r6\
&#x20;  421d0:	a463      	add	r4, pc, #396	@ (adr r4, 42360 \<OodleLZ_GetAllChunksCompressor+0x170>)\
&#x20;  421d2:	b2b5      	uxth	r5, r6\
&#x20;  421d4:	ef14 b2ba 	vqsub.s16	d11, d20, d26\
&#x20;  421d8:	a478      	add	r4, pc, #480	@ (adr r4, 423bc \<OodleLZ_GetAllChunksCompressor+0x1cc>)\
&#x20;  421da:	b2b5      	uxth	r5, r6\
&#x20;  421dc:	aeb9      	add	r6, sp, #740	@ 0x2e4\
&#x20;  421de:	b2b5      	uxth	r5, r6\
&#x20;  421e0:	e94a b2ba 	strd	fp, r2, [sl, #-744]	@ 0x2e8\
&#x20;  421e4:	e85c b2ba 			@ \<UNDEFINED> instruction: 0xe85cb2ba\
&#x20;  421e8:	a1dc      	add	r1, pc, #880	@ (adr r1, 4255c \<OodleLZ_GetCompressedStepForRawStep+0x58>)\
&#x20;  421ea:	b2b5      	uxth	r5, r6\
&#x20;  421ec:	a951      	add	r1, sp, #324	@ 0x144\
&#x20;  421ee:	b2b5      	uxth	r5, r6\
\
\
\========================= OodleKraken_Decode_Headerless =========================\
\
\
/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm\
\
\
Disassembly of section .text:\
\
0004424c \<OodleKraken_Decode_Headerless>:\
&#x20;  4424c:	0742      	lsls	r2, r0, #29\
&#x20;  4424e:	1db1      	adds	r1, r6, #6\
&#x20;  44250:	5b9f      	ldrh	r7, [r3, r6]\
&#x20;  44252:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  44254:	0235      	lsls	r5, r6, #8\
&#x20;  44256:	f4bc f4b6 	bl	ff900bc6 <\_end+0xff83659e>\
&#x20;  4425a:	4704      	bxns	r0\
&#x20;  4425c:	8db2      	ldrh	r2, [r6, #44]	@ 0x2c\
&#x20;  4425e:	f482 0d1a 	eor.w	sp, r2, #10092544	@ 0x9a0000\
&#x20;  44262:	46fd      	mov	sp, pc\
&#x20;  44264:	82b2      	strh	r2, [r6, #20]\
&#x20;  44266:	9cb3      	ldr	r4, [sp, #716]	@ 0x2cc\
&#x20;  44268:	0d0a      	lsrs	r2, r1, #20\
&#x20;  4426a:	46fd      	mov	sp, pc\
&#x20;  4426c:	82b2      	strh	r2, [r6, #20]\
&#x20;  4426e:	f42a 59b2 	bic.w	r9, sl, #5696	@ 0x1640\
&#x20;  44272:	b2f2      	uxtb	r2, r6\
&#x20;  44274:	40ff      	lsrs	r7, r7\
&#x20;  44276:	b392      	cbz	r2, 442de \<OodleKraken_Decode_Headerless+0x92>\
&#x20;  44278:	f423 aaf7 	beq.w	2786a <\_\_gnu_Unwind_Find_exidx@plt+0x14052>\
&#x20;  4427c:	457c      	cmp	r4, pc\
&#x20;  4427e:	5e2e      	ldrsh	r6, [r5, r0]\
&#x20;  44280:	db0a      	blt.n	44298 \<OodleKraken_Decode_Headerless+0x4c>\
&#x20;  44282:	0372      	lsls	r2, r6, #13\
&#x20;  44284:	db4b      	blt.n	4431e \<OodleKraken_Decode_Headerless+0xd2>\
&#x20;  44286:	f03f 6fa7 	bics.w	pc, pc, #87556096	@ 0x5380000\
&#x20;  4428a:	457c      	cmp	r4, pc\
&#x20;  4428c:	5e38      	ldrsh	r0, [r7, r0]\
&#x20;  4428e:	fa85 f6ca 			@ \<UNDEFINED> instruction: 0xfa85f6ca\
&#x20;  44292:	dab2      	bge.n	441fa \<OodleLZ_CompressOptions_Validate+0xc2>\
&#x20;  44294:	dab4      	bge.n	44200 \<OodleLZ_CompressOptions_Validate+0xc8>\
&#x20;  44296:	038c      	lsls	r4, r1, #14\
&#x20;  44298:	fb87 92b2 			@ \<UNDEFINED> instruction: 0xfb8792b2\
&#x20;  4429c:	f987 44f2 	vst1.16			@ \<UNDEFINED> instruction: 0xf98744f2\
&#x20;  442a0:	d0cb      	beq.n	4423a \<OodleLZ_CompressOptions_Validate+0x102>\
&#x20;  442a2:	f6cb f6c9 	bl	ffb10038 <\_end+0xffa45a10>\
&#x20;  442a6:	f502 457c 	add.w	r5, r2, #64512	@ 0xfc00\
&#x20;  442aa:	5e32      	ldrsh	r2, [r6, r0]\
&#x20;  442ac:	92b2      	str	r2, [sp, #712]	@ 0x2c8\
&#x20;  442ae:	02b5      	lsls	r5, r6, #10\
&#x20;  442b0:	5a0f      	ldrh	r7, [r1, r0]\
&#x20;  442b2:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  442b4:	0f42      	lsrs	r2, r0, #29\
&#x20;  442b6:	5b65      	ldrh	r5, [r4, r5]\
&#x20;  442b8:	93b6      	str	r3, [sp, #728]	@ 0x2d8\
&#x20;  442ba:	9ab2      	ldr	r2, [sp, #712]	@ 0x2c8\
&#x20;  442bc:	5b65      	ldrh	r5, [r4, r5]\
&#x20;  442be:	01b0      	lsls	r0, r6, #6\
&#x20;  442c0:	62bd      	str	r5, [r7, #40]	@ 0x28\
&#x20;  442c2:	5b7f      	ldrh	r7, [r7, r5]\
&#x20;  442c4:	01b2      	lsls	r2, r6, #6\
&#x20;  442c6:	f4f1 5b7f 			@ \<UNDEFINED> instruction: 0xf4f15b7f\
&#x20;  442ca:	93b0      	str	r3, [sp, #704]	@ 0x2c0\
&#x20;  442cc:	f483 5b7f 	eor.w	fp, r3, #16320	@ 0x3fc0\
&#x20;  442d0:	b7b6      			@ \<UNDEFINED> instruction: 0xb7b6\
&#x20;  442d2:	f492 f4f8 	bl	ff8d6cc6 <\_end+0xff80c69e>\
&#x20;  442d6:	457c      	cmp	r4, pc\
&#x20;  442d8:	5faa      	ldrsh	r2, [r5, r6]\
&#x20;  442da:	02b5      	lsls	r5, r6, #10\
&#x20;  442dc:	5a0f      	ldrh	r7, [r1, r0]\
&#x20;  442de:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  442e0:	0f42      	lsrs	r2, r0, #29\
&#x20;  442e2:	faaf 93ba 			@ \<UNDEFINED> instruction: 0xfaaf93ba\
&#x20;  442e6:	f6ca dab2 	bl	ff70e84e <\_end+0xff644226>\
&#x20;  442ea:	dab0      	bge.n	4424e \<OodleKraken_Decode_Headerless+0x2>\
&#x20;  442ec:	f49a f522 	bl	ff8ded34 <\_end+0xff81470c>\
&#x20;  442f0:	f430 4308 	bics.w	r3, r0, #34816	@ 0x8800\
&#x20;  442f4:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  442f6:	62a9      	str	r1, [r5, #40]	@ 0x28\
&#x20;  442f8:	da4a      	bge.n	44390 <\_ZN3oo224Oodle_Core_Malloc_FailedEi+0x18>\
&#x20;  442fa:	f483 22b3 	eor.w	r2, r3, #366592	@ 0x59800\
&#x20;  442fe:	f4f8 db8a 	bl	ff53ca16 <\_end+0xff4723ee>\
&#x20;  44302:	f4f1 22b0 			@ \<UNDEFINED> instruction: 0xf4f122b0\
&#x20;  44306:	dbca      	blt.n	4429e \<OodleKraken_Decode_Headerless+0x52>\
&#x20;  44308:	4a7f      	ldr	r2, [pc, #508]	@ (44508 <\_ZN3oo233rrHuffman_ComputeTransmissionCostEPKjiPNS_16rrArenaAllocatorE+0x20>)\
&#x20;  4430a:	02b2      	lsls	r2, r6, #10\
&#x20;  4430c:	5b7f      	ldrh	r7, [r7, r5]\
&#x20;  4430e:	b8b1      			@ \<UNDEFINED> instruction: 0xb8b1\
&#x20;  44310:	f492 27b7 	eors.w	r7, r2, #374784	@ 0x5b800\
&#x20;  44314:	457c      	cmp	r4, pc\
&#x20;  44316:	5e4a      	ldrsh	r2, [r1, r1]\
&#x20;  44318:	f4b6 faa2 	bl	ffcfa860 <\_end+0xffc30238>\
&#x20;  4431c:	f6ca dab2 	bl	ff70e884 <\_end+0xff64425c>\
&#x20;  44320:	dab3      	bge.n	4428a \<OodleKraken_Decode_Headerless+0x3e>\
&#x20;  44322:	f4e2 f53a 	bl	ff926d9a <\_end+0xff85c772>\
&#x20;  44326:	f492 02b5 	eors.w	r2, r2, #5931008	@ 0x5a8000\
&#x20;  4432a:	5a0f      	ldrh	r7, [r1, r0]\
&#x20;  4432c:	bdb2      	pop	{r1, r4, r5, r7, pc}\
&#x20;  4432e:	0f42      	lsrs	r2, r0, #29\
&#x20;  44330:	f49a 457c 	eors.w	r5, sl, #64512	@ 0xfc00\
&#x20;  44334:	5efa      	ldrsh	r2, [r7, r3]\
&#x20;  44336:	457c      	cmp	r4, pc\
&#x20;  44338:	5e86      	ldrsh	r6, [r0, r2]\
&#x20;  4433a:	fabb f6ca 			@ \<UNDEFINED> instruction: 0xfabbf6ca\
&#x20;  4433e:	dab2      	bge.n	442a6 \<OodleKraken_Decode_Headerless+0x5a>\
&#x20;  44340:	dab4      	bge.n	442ac \<OodleKraken_Decode_Headerless+0x60>\
&#x20;  44342:	9cb2      	ldr	r4, [sp, #712]	@ 0x2c8\
&#x20;  44344:	6202      	str	r2, [r0, #32]\
&#x20;  44346:	fbb5 92b2 			@ \<UNDEFINED> instruction: 0xfbb592b2\
&#x20;  4434a:	f9b5 44f2 	ldrsh.w	r4, [r5, #1266]	@ 0x4f2\
&#x20;  4434e:	d030      	beq.n	443b2 <\_ZN3oo224Oodle_Core_Malloc_FailedEi+0x3a>\
&#x20;  44350:	f6cb f6c9 	bl	ffb100e6 <\_end+0xffa45abe>\
&#x20;  44354:	5515      	strb	r5, [r2, r4]\
&#x20;  44356:	0db2      	lsrs	r2, r6, #22\
&#x20;  44358:	84fc      	strh	r4, [r7, #38]	@ 0x26\
&#x20;  4435a:	b2ba      	uxth	r2, r7\
&#x20;  4435c:	84ae      	strh	r6, [r5, #36]	@ 0x24\
&#x20;  4435e:	b2ba      	uxth	r2, r7\
&#x20;  44360:	8746      	strh	r6, [r0, #58]	@ 0x3a\
&#x20;  44362:	b2ba      	uxth	r2, r7\
&#x20;  44364:	5da8      	ldrb	r0, [r5, r6]\
&#x20;  44366:	b2b4      	uxth	r4, r6\
&#x20;  44368:	b37a      	cbz	r2, 443ca <\_ZN3oo224Oodle_Core_Malloc_FailedEi+0x52>\
&#x20;  4436a:	b2b5      	uxth	r5, r6\
&#x20;  4436c:	8412      	strh	r2, [r2, #32]\
&#x20;  4436e:	b2ba      	uxth	r2, r7\
&#x20;  44370:	5d7a      	ldrb	r2, [r7, r5]\
&#x20;  44372:	b2b4      	uxth	r4, r6\
&#x20;  44374:	b090      	sub	sp, #64	@ 0x40\
&#x20;  44376:	b2b5      	uxth	r5, r6\
\
\
Saved: /content/drive/MyDrive/LQ_ANALYSIS/OUTPUT/libextractor_thumb_disassembly.txt\
\


\---------------------------------------------------------------------------&#x20;

FileNotFoundError                         Traceback (most recent call last)&#x20;

[/tmp/ipykernel_4034/2507524630.py](https://localhost:8080/#) in \<cell line: 0>()&#x20;**&#x20;    35** report = "\n".join(hits)&#x20;**&#x20;    36** path = SO.parent.parent.parent.parent / "OUTPUT" / "libextractor_call_references.txt" ---> 37 path.write_text(report, encoding="utf-8")&#x20;**&#x20;    38** &#x20;**&#x20;    39** print(report[:25000]) &#x20;

---

2 frames

---

[/usr/lib/python3.13/pathlib/\_local.py](https://localhost:8080/#) in open(self, mode, buffering, encoding, errors, newline)&#x20;**&#x20;   535**         if "b" not in mode:&#x20;**&#x20;   536**             encoding = io.text_encoding(encoding) --> 537         return io.open(self, mode, buffering, encoding, errors, newline)&#x20;**&#x20;   538** &#x20;**&#x20;   539**     def read_text(self, encoding=None, errors=None, newline=None): &#x20;

FileNotFoundError: [Errno 2] No such file or directory: '/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/OUTPUT/libextractor_call_references.txt'
