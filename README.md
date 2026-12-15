
===== extract_arm | exit=0 =====

/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm


Disassembly of section .text:

0003e240 <operator delete[](void*)+0x5ea4>:
   3e240:	594de0f3 	stmdbpl	sp, {r0, r1, r4, r5, r6, r7, sp, lr, pc}^
   3e244:	572fa2b6 			@ <UNDEFINED> instruction: 0x572fa2b6
   3e248:	52f2b2b3 	rscspl	r11, r2, #805306379	@ 0x3000000b
   3e24c:	50f962ba 	ldrhtpl	r6, [r9], #42	@ 0x2a
   3e250:	5a0f3a82 	bpl	40cc60 <_end+0x342638>

0003e254 <ExtractInit>:
   3e254:	5b9fff42 	blpl	fe83df64 <_end+0xfe77393c>
   3e258:	503f02aa 	eorspl	r0, pc, r10, lsr #5
   3e25c:	50ff62ba 	ldrhtpl	r6, [pc], #42
   3e260:	5312d2b2 	tstpl	r2, #536870923	@ 0x2000000b
   3e264:	572db236 			@ <UNDEFINED> instruction: 0x572db236
   3e268:	552db2b2 	strpl	r11, [sp, #-690]!	@ 0xfffffd4e
   3e26c:	51e2b2b2 	strhpl	r11, [r2, #34]!	@ 0x22
   3e270:	a8b2b2aa 	ldmge	r2!, {r1, r3, r5, r7, r9, r12, sp, pc}
   3e274:	5112b2aa 	tstpl	r2, r10, lsr #5
   3e278:	5312c2b1 	tstpl	r2, #268435467	@ 0x1000000b
   3e27c:	5312f2b0 	tstpl	r2, #176, 4	@ <UNPREDICTABLE>
   3e280:	5312e2b3 	tstpl	r2, #805306379	@ 0x3000000b
   3e284:	572932ba 			@ <UNDEFINED> instruction: 0x572932ba
   3e288:	594de3ef 	stmdbpl	sp, {r0, r1, r2, r3, r5, r6, r7, r8, r9, sp, lr, pc}^
   3e28c:	572da2d2 			@ <UNDEFINED> instruction: 0x572da2d2
   3e290:	4072b2e2 	rsbsmi	r11, r2, r2, ror #5
   3e294:	572d92ee 	strpl	r9, [sp, -lr, ror #5]!
   3e298:	531282b6 	tstpl	r2, #1610612747	@ 0x6000000b
   3e29c:	523da2b3 	eorspl	r10, sp, #805306379	@ 0x3000000b
   3e2a0:	552d92b0 	strpl	r9, [sp, #-688]!	@ 0xfffffd50
   3e2a4:	5733b2b2 			@ <UNDEFINED> instruction: 0x5733b2b2
   3e2a8:	5312a2b4 	tstpl	r2, #180, 4	@ 0x4000000b
   3e2ac:	503092ba 	ldrhtpl	r9, [r0], -r10
   3e2b0:	573292b2 			@ <UNDEFINED> instruction: 0x573292b2
   3e2b4:	511292b2 			@ <UNDEFINED> instruction: 0x511292b2
   3e2b8:	5a3fb332 	bpl	102af88 <_end+0xf60960>
   3e2bc:	573292a6 	ldrpl	r9, [r2, -r6, lsr #5]!
   3e2c0:	503292b6 	ldrhtpl	r9, [r2], -r6
   3e2c4:	46f0b83d 			@ <UNDEFINED> instruction: 0x46f0b83d
   3e2c8:	531292b7 	tstpl	r2, #1879048203	@ 0x7000000b
   3e2cc:	59b2bafc 	ldmibpl	r2!, {r2, r3, r4, r5, r6, r7, r9, r11, r12, sp, pc}
   3e2d0:	572db296 			@ <UNDEFINED> instruction: 0x572db296
   3e2d4:	552db2b2 	strpl	r11, [sp, #-690]!	@ 0xfffffd4e
   3e2d8:	572da292 			@ <UNDEFINED> instruction: 0x572da292
   3e2dc:	5032b2b3 	ldrhtpl	r11, [r2], -r3
   3e2e0:	523da2b3 	eorspl	r10, sp, #805306379	@ 0x3000000b
   3e2e4:	5733b2b2 			@ <UNDEFINED> instruction: 0x5733b2b2
   3e2e8:	50f962aa 	rscspl	r6, r9, r10, lsr #5
   3e2ec:	5a0f3f42 	bpl	40dffc <_end+0x3439d4>
   3e2f0:	b2ba13be 	adcslt	r1, r10, #-134217726	@ 0xf8000002
   3e2f4:	b2ba126e 	adcslt	r1, r10, #-536870906	@ 0xe0000006
   3e2f8:	b2ba24ca 	adcslt	r2, r10, #-905969664	@ 0xca000000
   3e2fc:	b2ba1212 	adcslt	r1, r10, #536870913	@ 0x20000001
   3e300:	b2ba1226 	adcslt	r1, r10, #1610612738	@ 0x60000002

0003e304 <ExtractUnInit>:
   3e304:	5b9ffea2 	blpl	fe83dd94 <_end+0xfe77376c>
   3e308:	503f02ba 	ldrhtpl	r0, [pc], -r10
   3e30c:	572df2e6 	strpl	pc, [sp, -r6, ror #5]!
   3e310:	572db2e6 	strpl	r11, [sp, -r6, ror #5]!
   3e314:	523df2b6 	eorspl	pc, sp, #1610612747	@ 0x6000000b
   3e318:	552db2b2 	strpl	r11, [sp, #-690]!	@ 0xfffffd4e
   3e31c:	50e2b2b3 	strhtpl	r11, [r2], #35	@ 0x23
   3e320:	5736b2b2 			@ <UNDEFINED> instruction: 0x5736b2b2
   3e324:	7a0f3ea2 	bvc	40ddb4 <_end+0x34378c>
   3e328:	572db2f2 			@ <UNDEFINED> instruction: 0x572db2f2
   3e32c:	552db2b2 	strpl	r11, [sp, #-690]!	@ 0xfffffd4e
   3e330:	59b2ba8e 	ldmibpl	r2!, {r1, r2, r3, r7, r9, r11, r12, sp, pc}
   3e334:	572db28a 	strpl	r11, [sp, -r10, lsl #5]!
   3e338:	552db2b2 	strpl	r11, [sp, #-690]!	@ 0xfffffd4e
   3e33c:	51e2b2b2 	strhpl	r11, [r2, #34]!	@ 0x22
   3e340:	b8b2b2b0 	ldmlt	r2!, {r4, r5, r7, r9, r12, sp, pc}
   3e344:	5722a2b2 			@ <UNDEFINED> instruction: 0x5722a2b2
   3e348:	5723a2aa 	strpl	r10, [r3, -r10, lsr #5]!
   3e34c:	539d4d83 	orrspl	r4, sp, #8384	@ 0x20c0
   3e350:	572db292 			@ <UNDEFINED> instruction: 0x572db292
   3e354:	5112a2b2 			@ <UNDEFINED> instruction: 0x5112a2b2
   3e358:	5736a2b2 			@ <UNDEFINED> instruction: 0x5736a2b2
   3e35c:	523db2b2 	eorspl	r11, sp, #536870923	@ 0x2000000b
   3e360:	5732a2b2 			@ <UNDEFINED> instruction: 0x5732a2b2
   3e364:	5a0f3ea2 	bpl	40ddf4 <_end+0x3437cc>
   3e368:	b2ba12d2 	adcslt	r1, r10, #536870925	@ 0x2000000d
   3e36c:	b2ba12ee 	adcslt	r1, r10, #-536870898	@ 0xe000000e
   3e370:	b2ba12fe 	adcslt	r1, r10, #-536870897	@ 0xe000000f
   3e374:	b2ba12f2 	adcslt	r1, r10, #536870927	@ 0x2000000f
   3e378:	b2ba12ae 	adcslt	r1, r10, #-536870902	@ 0xe000000a

0003e37c <ExtractFile>:
   3e37c:	572d92b6 			@ <UNDEFINED> instruction: 0x572d92b6
   3e380:	552d92b0 	strpl	r9, [sp, #-688]!	@ 0xfffffd50
   3e384:	58b2b10d 	ldmpl	r2!, {r0, r2, r3, r8, r12, sp, pc}
   3e388:	b2ba2d4a 	adcslt	r2, r10, #4736	@ 0x1280

0003e38c <ExtractFile2>:
   3e38c:	572d82b6 			@ <UNDEFINED> instruction: 0x572d82b6
   3e390:	552d82b1 	strpl	r8, [sp, #-689]!	@ 0xfffffd4f
   3e394:	58b2b0e0 	ldmpl	r2!, {r5, r6, r7, r12, sp, pc}
   3e398:	b2ba2d5a 	adcslt	r2, r10, #5760	@ 0x1680
   3e39c:	572db2b6 			@ <UNDEFINED> instruction: 0x572db2b6
/usr/bin/arm-linux-gnueabihf-objdump: /content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so: version count (831) does not match symbol count (846)


===== oodle_thumb | exit=0 =====

/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm


Disassembly of section .text:

00041af0 <OodleLZ_Decompress>:
   41af0:	0742      	lsls	r2, r0, #29
   41af2:	1db1      	adds	r1, r6, #6
   41af4:	5b9f      	ldrh	r7, [r3, r6]
   41af6:	bdb2      	pop	{r1, r4, r5, r7, pc}
   41af8:	0223      	lsls	r3, r4, #8
   41afa:	f4be 4a6d 			@ <UNDEFINED> instruction: 0xf4be4a6d
   41afe:	a486      	add	r4, pc, #536	@ (adr r4, 41d18 <OodleLZ_Decompress+0x228>)
   41b00:	f433 4a6d 	bics.w	sl, r3, #60672	@ 0xed00
   41b04:	b49e      	push	{r1, r2, r3, r4, r7}
   41b06:	f6cb f428 	bl	ffb0d35a <_end+0xffa42d32>
   41b0a:	f6ca f421 	bl	ffb0c350 <_end+0xffa41d28>
   41b0e:	dabb      	bge.n	41a88 <OodleLZDecoder_DecodeSome+0xd84>
   41b10:	dab2      	bge.n	41a78 <OodleLZDecoder_DecodeSome+0xd74>
   41b12:	dab2      	bge.n	41a7a <OodleLZDecoder_DecodeSome+0xd76>
   41b14:	dabb      	bge.n	41a8e <OodleLZDecoder_DecodeSome+0xd8a>
   41b16:	4af5      	ldr	r2, [pc, #980]	@ (41eec <OodleLZ_Decompress+0x3fc>)
   41b18:	be96      	bkpt	0x0096
   41b1a:	01db      	lsls	r3, r3, #7
   41b1c:	4a6d      	ldr	r2, [pc, #436]	@ (41cd4 <OodleLZ_Decompress+0x1e4>)
   41b1e:	b4aa      	push	{r1, r3, r5, r7}
   41b20:	90b2      	str	r0, [sp, #712]	@ 0x2c8
   41b22:	91b2      	str	r1, [sp, #712]	@ 0x2c8
   41b24:	f6ca f53a 	bl	ffb0c59c <_end+0xffa41f74>
   41b28:	f4b7 4309 			@ <UNDEFINED> instruction: 0xf4b74309
   41b2c:	bdb2      	pop	{r1, r4, r5, r7, pc}
   41b2e:	629a      	str	r2, [r3, #40]	@ 0x28
   41b30:	430b      	orrs	r3, r1
   41b32:	bdb2      	pop	{r1, r4, r5, r7, pc}
   41b34:	42b2      	cmp	r2, r6
   41b36:	306e      	adds	r0, #110	@ 0x6e
   41b38:	4308      	orrs	r0, r1
   41b3a:	bdb2      	pop	{r1, r4, r5, r7, pc}
   41b3c:	6281      	str	r1, [r0, #40]	@ 0x28
   41b3e:	dbc8      	blt.n	41ad2 <OodleLZ_Compressor_GetName+0xa>
   41b40:	98b2      	ldr	r0, [sp, #712]	@ 0x2c8
   41b42:	62f4      	str	r4, [r6, #44]	@ 0x2c
   41b44:	44fd      	add	sp, pc
   41b46:	c24d      	stmia	r2!, {r0, r2, r3, r6}
   41b48:	5919      	ldr	r1, [r3, r4]
   41b4a:	b3b0      	cbz	r0, 41bba <OodleLZ_Decompress+0xca>
   41b4c:	4072      	eors	r2, r6
   41b4e:	b2b1      	uxth	r1, r6
   41b50:	f0b3 62f6 			@ <UNDEFINED> instruction: 0xf0b362f6
   41b54:	4563      	cmp	r3, ip
   41b56:	5a96      	ldrh	r6, [r2, r2]
   41b58:	4a6d      	ldr	r2, [pc, #436]	@ (41d10 <OodleLZ_Decompress+0x220>)
   41b5a:	b752      			@ <UNDEFINED> instruction: 0xb752
   41b5c:	f6ca dab2 	bl	ff70c0c4 <_end+0xff641a9c>
   41b60:	dab4      	bge.n	41acc <OodleLZ_Compressor_GetName+0x4>
   41b62:	0124      	lsls	r4, r4, #4
   41b64:	4a6d      	ldr	r2, [pc, #436]	@ (41d1c <OodleLZ_Decompress+0x22c>)
   41b66:	a76a      	add	r7, pc, #424	@ (adr r7, 41d10 <OodleLZ_Decompress+0x220>)
   41b68:	92b2      	str	r2, [sp, #712]	@ 0x2c8
   41b6a:	4a6d      	ldr	r2, [pc, #436]	@ (41d20 <OodleLZ_Decompress+0x230>)
   41b6c:	876a      	strh	r2, [r5, #58]	@ 0x3a
   41b6e:	40f2      	lsrs	r2, r6
   41b70:	e076      	b.n	41c60 <OodleLZ_Decompress+0x170>
   41b72:	f6cb f6c9 	bl	ffb0d908 <_end+0xffa432e0>
   41b76:	5295      	strh	r5, [r2, r2]
   41b78:	42fd      	cmn	r5, r7
   41b7a:	874d      	strh	r5, [r1, #58]	@ 0x3a
   41b7c:	4309      	orrs	r1, r1
   41b7e:	bdb2      	pop	{r1, r4, r5, r7, pc}
   41b80:	6364      	str	r4, [r4, #52]	@ 0x34
   41b82:	4563      	cmp	r3, ip
   41b84:	5abc      	ldrh	r4, [r7, r2]
   41b86:	4a6d      	ldr	r2, [pc, #436]	@ (41d3c <OodleLZ_Decompress+0x24c>)
   41b88:	b4fe      	push	{r1, r2, r3, r4, r5, r6, r7}
   41b8a:	f6ca dab2 	bl	ff70c0f2 <_end+0xff641aca>
   41b8e:	dab4      	bge.n	41afa <OodleLZ_Decompress+0xa>
   41b90:	036c      	lsls	r4, r5, #13
   41b92:	4a6d      	ldr	r2, [pc, #436]	@ (41d48 <OodleLZ_Decompress+0x258>)
   41b94:	a4f6      	add	r4, pc, #984	@ (adr r4, 41f70 <OodleLZ_Decompress+0x480>)
   41b96:	92b2      	str	r2, [sp, #712]	@ 0x2c8
   41b98:	4a6d      	ldr	r2, [pc, #436]	@ (41d50 <OodleLZ_Decompress+0x260>)
   41b9a:	84f2      	strh	r2, [r6, #38]	@ 0x26
   41b9c:	40f2      	lsrs	r2, r6
   41b9e:	e014      	b.n	41bca <OodleLZ_Decompress+0xda>
   41ba0:	f6cb f6c9 	bl	ffb0d936 <_end+0xffa4330e>
   41ba4:	52a2      	strh	r2, [r4, r2]
   41ba6:	4562      	cmp	r2, ip
   41ba8:	5d4e      	ldrb	r6, [r1, r5]
   41baa:	4a6d      	ldr	r2, [pc, #436]	@ (41d60 <OodleLZ_Decompress+0x270>)
   41bac:	b4a2      	push	{r1, r5, r7}
   41bae:	f6ca dab2 	bl	ff70c116 <_end+0xff641aee>
   41bb2:	dab4      	bge.n	41b1e <OodleLZ_Decompress+0x2e>
   41bb4:	03fc      	lsls	r4, r7, #15
   41bb6:	4a6d      	ldr	r2, [pc, #436]	@ (41d6c <OodleLZ_Decompress+0x27c>)
   41bb8:	a4ba      	add	r4, pc, #744	@ (adr r4, 41ea4 <OodleLZ_Decompress+0x3b4>)
   41bba:	92b2      	str	r2, [sp, #712]	@ 0x2c8
   41bbc:	4a6d      	ldr	r2, [pc, #436]	@ (41d74 <OodleLZ_Decompress+0x284>)
   41bbe:	84b6      	strh	r6, [r6, #36]	@ 0x24
   41bc0:	40f2      	lsrs	r2, r6
   41bc2:	e019      	b.n	41bf8 <OodleLZ_Decompress+0x108>
   41bc4:	f6cb f6c9 	bl	ffb0d95a <_end+0xffa43332>
   41bc8:	f502 4562 	add.w	r5, r2, #57856	@ 0xe200
   41bcc:	5d42      	ldrb	r2, [r0, r5]
   41bce:	96b2      	str	r6, [sp, #712]	@ 0x2c8
   41bd0:	5208      	strh	r0, [r1, r0]
   41bd2:	94b2      	str	r4, [sp, #712]	@ 0x2c8
   41bd4:	4af5      	ldr	r2, [pc, #980]	@ (41fac <OodleLZ_Decompress+0x4bc>)
   41bd6:	eef2 4af5 			@ <UNDEFINED> instruction: 0xeef24af5
   41bda:	0efa      	lsrs	r2, r7, #27
   41bdc:	52b6      	strh	r6, [r6, r2]
   41bde:	4af5      	ldr	r2, [pc, #980]	@ (41fb4 <OodleLZ_Decompress+0x4c4>)
   41be0:	9efa      	ldr	r6, [sp, #1000]	@ 0x3e8
   41be2:	f4bc 4af5 			@ <UNDEFINED> instruction: 0xf4bc4af5
   41be6:	eef2 f4fa 	mrc	4, 7, APSR_nzcv, cr2, cr10, {7}
   41bea:	f493 f4e0 	bl	ff8d55ae <_end+0xff80af86>
   41bee:	db0f      	blt.n	41c10 <OodleLZ_Decompress+0x120>
   41bf0:	4af5      	ldr	r2, [pc, #980]	@ (41fc8 <OodleLZ_Decompress+0x4d8>)
   41bf2:	fe8e 4563 	cdp2	5, 8, cr4, cr14, cr3, {3}
   41bf6:	5a9c      	ldrh	r4, [r3, r2]
   41bf8:	59b4      	ldr	r4, [r6, r6]
   41bfa:	b6b8      			@ <UNDEFINED> instruction: 0xb6b8
   41bfc:	f432 43ba 	bics.w	r3, r2, #23808	@ 0x5d00
/usr/bin/arm-linux-gnueabihf-objdump: /content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so: version count (831) does not match symbol count (846)


===== kraken_thumb | exit=0 =====

/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm


Disassembly of section .text:

0004424c <OodleKraken_Decode_Headerless>:
   4424c:	0742      	lsls	r2, r0, #29
   4424e:	1db1      	adds	r1, r6, #6
   44250:	5b9f      	ldrh	r7, [r3, r6]
   44252:	bdb2      	pop	{r1, r4, r5, r7, pc}
   44254:	0235      	lsls	r5, r6, #8
   44256:	f4bc f4b6 	bl	ff900bc6 <_end+0xff83659e>
   4425a:	4704      	bxns	r0
   4425c:	8db2      	ldrh	r2, [r6, #44]	@ 0x2c
   4425e:	f482 0d1a 	eor.w	sp, r2, #10092544	@ 0x9a0000
   44262:	46fd      	mov	sp, pc
   44264:	82b2      	strh	r2, [r6, #20]
   44266:	9cb3      	ldr	r4, [sp, #716]	@ 0x2cc
   44268:	0d0a      	lsrs	r2, r1, #20
   4426a:	46fd      	mov	sp, pc
   4426c:	82b2      	strh	r2, [r6, #20]
   4426e:	f42a 59b2 	bic.w	r9, sl, #5696	@ 0x1640
   44272:	b2f2      	uxtb	r2, r6
   44274:	40ff      	lsrs	r7, r7
   44276:	b392      	cbz	r2, 442de <OodleKraken_Decode_Headerless+0x92>
   44278:	f423 aaf7 	beq.w	2786a <__gnu_Unwind_Find_exidx@plt+0x14052>
   4427c:	457c      	cmp	r4, pc
   4427e:	5e2e      	ldrsh	r6, [r5, r0]
   44280:	db0a      	blt.n	44298 <OodleKraken_Decode_Headerless+0x4c>
   44282:	0372      	lsls	r2, r6, #13
   44284:	db4b      	blt.n	4431e <OodleKraken_Decode_Headerless+0xd2>
   44286:	f03f 6fa7 	bics.w	pc, pc, #87556096	@ 0x5380000
   4428a:	457c      	cmp	r4, pc
   4428c:	5e38      	ldrsh	r0, [r7, r0]
   4428e:	fa85 f6ca 			@ <UNDEFINED> instruction: 0xfa85f6ca
   44292:	dab2      	bge.n	441fa <OodleLZ_CompressOptions_Validate+0xc2>
   44294:	dab4      	bge.n	44200 <OodleLZ_CompressOptions_Validate+0xc8>
   44296:	038c      	lsls	r4, r1, #14
   44298:	fb87 92b2 			@ <UNDEFINED> instruction: 0xfb8792b2
   4429c:	f987 44f2 	vst1.16			@ <UNDEFINED> instruction: 0xf98744f2
   442a0:	d0cb      	beq.n	4423a <OodleLZ_CompressOptions_Validate+0x102>
   442a2:	f6cb f6c9 	bl	ffb10038 <_end+0xffa45a10>
   442a6:	f502 457c 	add.w	r5, r2, #64512	@ 0xfc00
   442aa:	5e32      	ldrsh	r2, [r6, r0]
   442ac:	92b2      	str	r2, [sp, #712]	@ 0x2c8
   442ae:	02b5      	lsls	r5, r6, #10
   442b0:	5a0f      	ldrh	r7, [r1, r0]
   442b2:	bdb2      	pop	{r1, r4, r5, r7, pc}
   442b4:	0f42      	lsrs	r2, r0, #29
   442b6:	5b65      	ldrh	r5, [r4, r5]
   442b8:	93b6      	str	r3, [sp, #728]	@ 0x2d8
   442ba:	9ab2      	ldr	r2, [sp, #712]	@ 0x2c8
   442bc:	5b65      	ldrh	r5, [r4, r5]
   442be:	01b0      	lsls	r0, r6, #6
   442c0:	62bd      	str	r5, [r7, #40]	@ 0x28
   442c2:	5b7f      	ldrh	r7, [r7, r5]
   442c4:	01b2      	lsls	r2, r6, #6
   442c6:	f4f1 5b7f 			@ <UNDEFINED> instruction: 0xf4f15b7f
   442ca:	93b0      	str	r3, [sp, #704]	@ 0x2c0
   442cc:	f483 5b7f 	eor.w	fp, r3, #16320	@ 0x3fc0
   442d0:	b7b6      			@ <UNDEFINED> instruction: 0xb7b6
   442d2:	f492 f4f8 	bl	ff8d6cc6 <_end+0xff80c69e>
   442d6:	457c      	cmp	r4, pc
   442d8:	5faa      	ldrsh	r2, [r5, r6]
   442da:	02b5      	lsls	r5, r6, #10
   442dc:	5a0f      	ldrh	r7, [r1, r0]
   442de:	bdb2      	pop	{r1, r4, r5, r7, pc}
   442e0:	0f42      	lsrs	r2, r0, #29
   442e2:	faaf 93ba 			@ <UNDEFINED> instruction: 0xfaaf93ba
   442e6:	f6ca dab2 	bl	ff70e84e <_end+0xff644226>
   442ea:	dab0      	bge.n	4424e <OodleKraken_Decode_Headerless+0x2>
   442ec:	f49a f522 	bl	ff8ded34 <_end+0xff81470c>
   442f0:	f430 4308 	bics.w	r3, r0, #34816	@ 0x8800
   442f4:	bdb2      	pop	{r1, r4, r5, r7, pc}
   442f6:	62a9      	str	r1, [r5, #40]	@ 0x28
   442f8:	da4a      	bge.n	44390 <oo2::Oodle_Core_Malloc_Failed(int)+0x18>
   442fa:	f483 22b3 	eor.w	r2, r3, #366592	@ 0x59800
   442fe:	f4f8 db8a 	bl	ff53ca16 <_end+0xff4723ee>
   44302:	f4f1 22b0 			@ <UNDEFINED> instruction: 0xf4f122b0
   44306:	dbca      	blt.n	4429e <OodleKraken_Decode_Headerless+0x52>
   44308:	4a7f      	ldr	r2, [pc, #508]	@ (44508 <oo2::rrHuffman_ComputeTransmissionCost(unsigned int const*, int, oo2::rrArenaAllocator*)+0x20>)
   4430a:	02b2      	lsls	r2, r6, #10
   4430c:	5b7f      	ldrh	r7, [r7, r5]
   4430e:	b8b1      			@ <UNDEFINED> instruction: 0xb8b1
   44310:	f492 27b7 	eors.w	r7, r2, #374784	@ 0x5b800
   44314:	457c      	cmp	r4, pc
   44316:	5e4a      	ldrsh	r2, [r1, r1]
   44318:	f4b6 faa2 	bl	ffcfa860 <_end+0xffc30238>
   4431c:	f6ca dab2 	bl	ff70e884 <_end+0xff64425c>
   44320:	dab3      	bge.n	4428a <OodleKraken_Decode_Headerless+0x3e>
   44322:	f4e2 f53a 	bl	ff926d9a <_end+0xff85c772>
   44326:	f492 02b5 	eors.w	r2, r2, #5931008	@ 0x5a8000
   4432a:	5a0f      	ldrh	r7, [r1, r0]
   4432c:	bdb2      	pop	{r1, r4, r5, r7, pc}
   4432e:	0f42      	lsrs	r2, r0, #29
   44330:	f49a 457c 	eors.w	r5, sl, #64512	@ 0xfc00
   44334:	5efa      	ldrsh	r2, [r7, r3]
   44336:	457c      	cmp	r4, pc
   44338:	5e86      	ldrsh	r6, [r0, r2]
   4433a:	fabb f6ca 			@ <UNDEFINED> instruction: 0xfabbf6ca
   4433e:	dab2      	bge.n	442a6 <OodleKraken_Decode_Headerless+0x5a>
   44340:	dab4      	bge.n	442ac <OodleKraken_Decode_Headerless+0x60>
   44342:	9cb2      	ldr	r4, [sp, #712]	@ 0x2c8
   44344:	6202      	str	r2, [r0, #32]
   44346:	fbb5 92b2 			@ <UNDEFINED> instruction: 0xfbb592b2
   4434a:	f9b5 44f2 	ldrsh.w	r4, [r5, #1266]	@ 0x4f2
   4434e:	d030      	beq.n	443b2 <oo2::Oodle_Core_Malloc_Failed(int)+0x3a>
   44350:	f6cb f6c9 	bl	ffb100e6 <_end+0xffa45abe>
   44354:	5515      	strb	r5, [r2, r4]
   44356:	0db2      	lsrs	r2, r6, #22
   44358:	84fc      	strh	r4, [r7, #38]	@ 0x26
   4435a:	b2ba      	uxth	r2, r7
   4435c:	84ae      	strh	r6, [r5, #36]	@ 0x24
   4435e:	b2ba      	uxth	r2, r7
   44360:	8746      	strh	r6, [r0, #58]	@ 0x3a
   44362:	b2ba      	uxth	r2, r7
   44364:	5da8      	ldrb	r0, [r5, r6]
   44366:	b2b4      	uxth	r4, r6
   44368:	b37a      	cbz	r2, 443ca <oo2::Oodle_Core_Malloc_Failed(int)+0x52>
   4436a:	b2b5      	uxth	r5, r6
   4436c:	8412      	strh	r2, [r2, #32]
   4436e:	b2ba      	uxth	r2, r7
   44370:	5d7a      	ldrb	r2, [r7, r5]
   44372:	b2b4      	uxth	r4, r6
   44374:	b090      	sub	sp, #64	@ 0x40
   44376:	b2b5      	uxth	r5, r6

00044378 <oo2::Oodle_Core_Malloc_Failed(int)>:
   44378:	0702      	lsls	r2, r0, #28
   4437a:	1db0      	adds	r0, r6, #6
   4437c:	0230      	lsls	r0, r6, #8
   4437e:	Address 0x4437e is out of bounds.

/usr/bin/arm-linux-gnueabihf-objdump: /content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so: version count (831) does not match symbol count (846)


===== unwind | exit=0 =====

Unwind section '.ARM.exidx' at offset 0xa94b4 contains 1766 entries:

0x13830: 0x1 [cantunwind]

0x138a8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x138ac: 0x1 [cantunwind]

0x138cc: @0xb00a4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x13944: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x13954: 0x1 [cantunwind]

0x13998: @0xacbe4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x139b8: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x13a04: @0xacbf0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x13a94: @0xacbfc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x13b64: @0xacc08
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x13c92: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x13cc8: @0xacc14
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x13d34: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x13d48: @0xacc20
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x1407c: @0xacc2c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x1411e: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x14150: @0xacc38
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x143f0: @0xacc48
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x1445c: @0xacc54
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x148f0: @0xacc60
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x15876: @0xacc6c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x15918: @0xacc78
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x15940: @0xacc84
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x159ac: @0xacc90
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x159f8: @0xacc9c
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x15a98: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x15ae0: @0xacca8
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x15b74: @0xaccb4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x16550: @0xaccc0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x16660: @0xacccc
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x166d0: @0xaccd8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x1670c: @0xacce4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x16726: @0xaccf0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x16758: @0xaccfc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x1679c: @0xacd08
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x167d8: @0xacd14
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x167f8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x16854: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x16918: @0xacd20
  Personality routine: 0x12840

0x179f0: @0xace64
  Personality routine: 0x12840

0x17a64: @0xace80
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x17af0: 0x1 [cantunwind]

0x17b30: @0xace8c
  Personality routine: 0x12840

0x17b74: @0xacea8
  Personality routine: 0x12840

0x17bbc: @0xacec4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x17c48: 0x1 [cantunwind]

0x17c88: @0xaced0
  Personality routine: 0x12840

0x17ccc: @0xaceec
  Personality routine: 0x12840

0x17d14: 0x1 [cantunwind]

0x17d70: @0xacf08
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x17dd8: @0xacf14
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x17e40: @0xacf20
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x17ea8: @0xacf2c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x17f10: 0x1 [cantunwind]

0x17f18: @0xacf38
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x17fac: @0xacf44
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x18040: @0xacf50
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x180d4: @0xacf5c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x18168: @0xacf68
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x181c4: 0x1 [cantunwind]

0x18204: @0xacf74
  Personality routine: 0x12840

0x18248: @0xacf90
  Personality routine: 0x12840

0x18290: @0xacfac
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x18314: @0xacfb8
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1837c: @0xacfc4
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x1844c: @0xacfd0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x184b4: @0xacfdc
  Personality routine: 0x12840

0x18510: @0xad000
  Personality routine: 0x12840

0x18584: 0x1 [cantunwind]

0x18588: @0xad01c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x18608: @0xad028
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x18668: @0xad034
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x186ec: @0xad040
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x18770: @0xad04c
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x187f4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x18810: @0xad058
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x18870: @0xad064
  Personality routine: 0x12840

0x18a54: @0xad098
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x18af0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x18b28: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x18c9c: @0xad0a4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x18cfc: @0xad0b0
  Personality routine: 0x12840

0x19570: @0xad198
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x195fc: 0x1 [cantunwind]

0x1963c: @0xad1a4
  Personality routine: 0x12840

0x1969c: @0xad1c4
  Personality routine: 0x12840

0x19700: @0xad1e4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x19754: @0xad1f0
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x197bc: @0xad1fc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1982c: 0x1 [cantunwind]

0x19894: @0xad208
  Personality routine: 0x12840

0x19944: @0xad228
  Personality routine: 0x12840

0x19c7c: 0x1 [cantunwind]

0x19d60: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x19e5c: 0x1 [cantunwind]

0x19f74: @0xad26c
  Personality routine: 0x12840

0x1a9c4: 0x1 [cantunwind]

0x1aa88: @0xad28c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x1ad54: @0xad298
  Personality routine: 0x12840

0x1af58: @0xad31c
  Personality routine: 0x12840

0x1afec: @0xad34c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b058: @0xad358
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b11c: 0x1 [cantunwind]

0x1b15c: @0xad364
  Personality routine: 0x12840

0x1b1ec: @0xad380
  Personality routine: 0x12840

0x1b280: 0x1 [cantunwind]

0x1b29c: @0xad39c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b2c8: @0xad3a8
  Personality routine: 0x12840

0x1b358: 0x1 [cantunwind]

0x1b51c: @0xad3c8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b594: @0xad3d4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b670: 0x1 [cantunwind]

0x1b72c: @0xad3e0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b794: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x1b800: @0xad3ec
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b8a0: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x1b8e4: @0xad3f8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b93c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x1b964: @0xad404
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1b998: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x1ba84: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x1bb28: @0xad410
  Personality routine: 0x12840

0x1be90: @0xad440
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x1bfac: @0xad44c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1bfe4: @0xad458
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1c014: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x1c350: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x1c3d0: @0xad464
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1c470: @0xad470
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x1c510: @0xad47c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1c55c: @0xad488
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1c5c0: @0xad494
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1c5e4: @0xad4a0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1c660: @0xad4ac
  Personality routine: 0x12840

0x1c7f0: @0xad4cc
  Personality routine: 0x12840

0x1d044: @0xad5cc
  Personality routine: 0x12840

0x1d5d8: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x1d75c: @0xad5f0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1d7ec: @0xad5fc
  Personality routine: 0x12840

0x1d8a4: @0xad620
  Personality routine: 0x12840

0x1dcf8: @0xad6a0
  Personality routine: 0x12840

0x1e6a0: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x1e7dc: @0xad738
  Personality routine: 0x12840

0x1edb4: @0xad784
  Personality routine: 0x12840

0x1ee4c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x1ee70: @0xad7b4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1eec4: @0xad7c0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1ef10: @0xad7cc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1ef5c: @0xad7d8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1ef94: @0xad7e4
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x1f054: @0xad7f0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1f0ac: @0xad7fc
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1f114: @0xad808
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1f17c: @0xad814
  Personality routine: 0x12840

0x1f1d4: @0xad830
  Personality routine: 0x12840

0x1f444: @0xad854
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1f4e8: @0xad860
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xfd pop {r4, r6, r7, r8, r9, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1f570: 0x1 [cantunwind]

0x1f600: @0xad86c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1f654: @0xad878
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x1f6d4: 0x1 [cantunwind]

0x1f6fc: @0xad884
  Personality routine: 0x12840

0x1f730: @0xad8a0
  Personality routine: 0x12840

0x1f764: 0x1 [cantunwind]

0x1f944: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x1f950: @0xad8bc
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x1fa90: @0xad8c8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1fb00: @0xad8d4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1fb60: @0xad8e0
  Personality routine: 0x12840

0x1fcc4: @0xad904
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x1fd30: 0x1 [cantunwind]

0x1fe30: @0xad910
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x1fe78: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x1fe9c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x1fecc: 0x1 [cantunwind]

0x200f4: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x20720: @0xad91c
  Personality routine: 0x12840

0x207ac: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2095c: @0xad940
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2099c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x20a30: @0xad94c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x20acc: @0xad958
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x20b24: @0xad964
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x20ba4: @0xad970
  Personality routine: 0x12840

0x20df8: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x20fa0: @0xad990
  Personality routine: 0x12840

0x211d4: 0x1 [cantunwind]

0x212f4: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x21468: @0xad9c4
  Personality routine: 0x12840

0x215d8: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x21724: @0xad9fc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x217d4: @0xada08
  Personality routine: 0x12840

0x21c0c: @0xada30
  Personality routine: 0x12840

0x21ec4: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x22058: @0xada58
  Personality routine: 0x12840

0x22398: @0xadabc
  Personality routine: 0x12840

0x226bc: @0xadb0c
  Personality routine: 0x12840

0x22ba8: @0xadb74
  Personality routine: 0x12840

0x22e7c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x22f7c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x22f84: @0xadbc4
  Personality routine: 0x12840

0x23eac: 0x1 [cantunwind]

0x24010: @0xadc78
  Personality routine: 0x12840

0x244a4: @0xadcbc
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x24620: @0xadcc8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x246a8: @0xadcd4
  Personality routine: 0x12840

0x24734: 0x1 [cantunwind]

0x247d4: @0xadcf0
  Personality routine: 0x12840

0x24834: @0xadd0c
  Personality routine: 0x12840

0x248c4: @0xadd28
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2494c: @0xadd34
  Personality routine: 0x12840

0x249b4: @0xadd50
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x24a40: 0x1 [cantunwind]

0x24a84: @0xadd5c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x24ae0: @0xadd68
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x24b48: @0xadd74
  Personality routine: 0x12840

0x24c1c: @0xadd90
  Personality routine: 0x12840

0x24d08: @0xaddbc
  Personality routine: 0x12840

0x24e0c: 0x1 [cantunwind]

0x24e44: @0xadde0
  Personality routine: 0x12840

0x24f04: 0x1 [cantunwind]

0x24fb4: @0xade00
  Personality routine: 0x12840

0x253e8: @0xade54
  Personality routine: 0x12840

0x25424: 0x1 [cantunwind]

0x25434: @0xade70
  Personality routine: 0x12840

0x2598c: @0xadf18
  Personality routine: 0x12840

0x25a8c: @0xadf60
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x25ab0: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x25ba8: @0xadf6c
  Personality routine: 0x12840

0x260b0: @0xae024
  Personality routine: 0x12840

0x268c8: @0xae11c
  Personality routine: 0x12840

0x269ec: @0xae150
  Personality routine: 0x12840

0x26a78: @0xae174
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x26b18: @0xae180
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x26ba4: @0xae18c
  Personality routine: 0x12840

0x26c08: @0xae1b0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x26cf4: 0x1 [cantunwind]

0x26dc0: @0xae1bc
  Personality routine: 0x12840

0x26e34: @0xae1d8
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x26e88: @0xae1e4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x26ee0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x26f40: @0xae1f0
  Personality routine: 0x12840

0x26fb4: @0xae20c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x2703c: @0xae218
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x2709c: @0xae224
  Personality routine: 0x12840

0x27148: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x27150: @0xae25c
  Personality routine: 0x12840

0x273a0: 0x1 [cantunwind]

0x274bc: @0xae2b0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x27550: 0x1 [cantunwind]

0x27560: @0xae2bc
  Personality routine: 0x12840

0x27694: @0xae2d8
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x27768: @0xae2e4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2780c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x278d8: @0xae2f0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x27930: @0xae2fc
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x27a38: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x27aa8: 0x1 [cantunwind]

0x27b7c: @0xae308
  Personality routine: 0x12840

0x27d54: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x27d5c: 0x1 [cantunwind]

0x27d7c: @0xae350
  Personality routine: 0x12840

0x28174: @0xae3d0
  Personality routine: 0x12840

0x283d4: @0xae418
  Personality routine: 0x12840

0x28814: @0xae490
  Personality routine: 0x12840

0x289b4: @0xae4cc
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x28a50: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x28ba8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x28bb0: @0xae4d8
  Personality routine: 0x12840

0x2921c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x29224: @0xae578
  Personality routine: 0x12840

0x293ac: 0x1 [cantunwind]

0x293f4: @0xae5b8
  Personality routine: 0x12840

0x294a4: @0xae5dc
  Personality routine: 0x12840

0x29518: @0xae5f8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x29570: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x295f8: @0xae604
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x29640: @0xae610
  Personality routine: 0x12840

0x296a8: @0xae62c
  Personality routine: 0x12840

0x29704: @0xae650
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x29790: 0x1 [cantunwind]

0x297d0: @0xae65c
  Personality routine: 0x12840

0x29814: @0xae678
  Personality routine: 0x12840

0x2985c: @0xae694
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x29920: 0x1 [cantunwind]

0x29960: @0xae6a0
  Personality routine: 0x12840

0x299a8: @0xae6bc
  Personality routine: 0x12840

0x299f4: 0x1 [cantunwind]

0x29a10: @0xae6d8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x29a3c: @0xae6e4
  Personality routine: 0x12840

0x29a80: @0xae6fc
  Personality routine: 0x12840

0x29ad0: @0xae718
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x29b2c: 0x1 [cantunwind]

0x29b6c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x29b88: @0xae724
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x29bec: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x29c08: @0xae730
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x29c70: @0xae73c
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x29cf4: 0x1 [cantunwind]

0x29cf8: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x29d08: @0xae748
  Personality routine: 0x12840

0x29d94: 0x1 [cantunwind]

0x29dec: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x29e08: @0xae764
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x29e98: @0xae770
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x29ef4: 0x1 [cantunwind]

0x29f34: @0xae77c
  Personality routine: 0x12840

0x29f78: @0xae798
  Personality routine: 0x12840

0x29fc0: 0x1 [cantunwind]

0x2a070: @0xae7b4
  Personality routine: 0x12840

0x2a1c4: @0xae7e8
  Personality routine: 0x12840

0x2a408: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2a418: 0x1 [cantunwind]

0x2a628: @0xae82c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x2a6a8: 0x1 [cantunwind]

0x2a724: @0xae838
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2a790: @0xae844
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x2a8bc: @0xae850
  Personality routine: 0x12840

0x2a9cc: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2aa64: @0xae88c
  Personality routine: 0x12840

0x2ab74: @0xae8c8
  Personality routine: 0x12840

0x2ac58: @0xae900
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x2ada8: @0xae90c
  Personality routine: 0x12840

0x2aeb8: @0xae948
  Personality routine: 0x12840

0x2af9c: @0xae980
  Personality routine: 0x12840

0x2b048: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2b114: @0xae9b4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b190: @0xae9c0
  Personality routine: 0x12840

0x2b1f4: 0x1 [cantunwind]

0x2b228: @0xae9dc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b2b8: @0xae9e8
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b324: @0xae9f4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b388: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x2b400: 0x1 [cantunwind]

0x2b460: @0xaea00
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b4c4: @0xaea0c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b550: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x2b578: @0xaea18
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b5fc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2b624: @0xaea24
  Personality routine: 0x12840

0x2b66c: 0x1 [cantunwind]

0x2b6a0: @0xaea40
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b6e0: @0xaea4c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b730: @0xaea58
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b750: @0xaea64
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b770: @0xaea70
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b7cc: 0x1 [cantunwind]

0x2b810: @0xaea7c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b89c: 0x1 [cantunwind]

0x2b940: @0xaea88
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2b99c: 0x1 [cantunwind]

0x2b9e0: @0xaea94
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2baa4: 0x1 [cantunwind]

0x2bb00: @0xaeaa0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2bb2c: @0xaeaac
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2bbf0: 0x1 [cantunwind]

0x2bc4c: @0xaeab8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2bc78: 0x1 [cantunwind]

0x2bcbc: @0xaeac4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2bd34: @0xaead0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2bd64: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2be1c: @0xaeadc
  Personality routine: 0x12840

0x2bf18: 0x1 [cantunwind]

0x2c04c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2c2c0: @0xaeb0c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c30c: @0xaeb18
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c358: @0xaeb24
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c38c: @0xaeb30
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c3c0: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2c50c: @0xaeb3c
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c5f0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2c5f8: @0xaeb48
  Personality routine: 0x12840

0x2c78c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2c794: @0xaeb88
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c7e4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2c810: @0xaeb94
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c874: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2c87c: @0xaeba0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c8c8: @0xaebac
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c914: @0xaebb8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c948: @0xaebc4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2c97c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2cba8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2cbd0: @0xaebd0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2cc14: @0xaebdc
  Personality routine: 0x12840

0x2cc34: @0xaebf8
  Personality routine: 0x12840

0x2cedc: 0x1 [cantunwind]

0x2cf38: @0xaec1c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2cf64: 0x1 [cantunwind]

0x2cf80: @0xaec28
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2cfb0: 0x1 [cantunwind]

0x2cfcc: @0xaec34
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2cffc: 0x1 [cantunwind]

0x2d018: @0xaec40
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d048: 0x1 [cantunwind]

0x2d064: @0xaec4c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d094: 0x1 [cantunwind]

0x2d0b0: @0xaec58
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d0e0: 0x1 [cantunwind]

0x2d0fc: @0xaec64
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d12c: 0x1 [cantunwind]

0x2d148: @0xaec70
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d178: 0x1 [cantunwind]

0x2d194: @0xaec7c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d1c4: 0x1 [cantunwind]

0x2d1e4: @0xaec88
  Personality routine: 0x12840

0x2d248: @0xaeca8
  Personality routine: 0x12840

0x2d26c: 0x1 [cantunwind]

0x2d290: @0xaecc8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d348: @0xaecd4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d398: @0xaece0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d3d8: @0xaecec
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d480: @0xaecf8
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2d4dc: 0x1 [cantunwind]

0x2d4f0: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2d694: 0x1 [cantunwind]

0x2d708: @0xaed04
  Personality routine: 0x12840

0x2d84c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2da44: 0x1 [cantunwind]

0x2dae0: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2dc90: 0x1 [cantunwind]

0x2dd1c: @0xaed44
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x2dde0: @0xaed50
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2de2c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2e0bc: 0x1 [cantunwind]

0x2e130: @0xaed5c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2e194: @0xaed68
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2e250: @0xaed74
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x2e280: @0xaed80
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2e30c: 0x1 [cantunwind]

0x2e34c: @0xaed8c
  Personality routine: 0x12840

0x2e390: @0xaeda8
  Personality routine: 0x12840

0x2e3d8: @0xaedc4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2e494: 0x1 [cantunwind]

0x2e4d4: @0xaedd0
  Personality routine: 0x12840

0x2e518: @0xaedec
  Personality routine: 0x12840

0x2e560: @0xaee08
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2e61c: 0x1 [cantunwind]

0x2e65c: @0xaee14
  Personality routine: 0x12840

0x2e6b0: @0xaee30
  Personality routine: 0x12840

0x2e708: @0xaee4c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2e7c4: 0x1 [cantunwind]

0x2e804: @0xaee58
  Personality routine: 0x12840

0x2e858: @0xaee74
  Personality routine: 0x12840

0x2e8b0: @0xaee90
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2e93c: 0x1 [cantunwind]

0x2e97c: @0xaee9c
  Personality routine: 0x12840

0x2e9c0: @0xaeeb8
  Personality routine: 0x12840

0x2ea08: @0xaeed4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2eac4: 0x1 [cantunwind]

0x2eb04: @0xaeee0
  Personality routine: 0x12840

0x2eb48: @0xaeefc
  Personality routine: 0x12840

0x2eb90: @0xaef18
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2ec4c: 0x1 [cantunwind]

0x2ec8c: @0xaef24
  Personality routine: 0x12840

0x2ece0: @0xaef40
  Personality routine: 0x12840

0x2ed38: @0xaef5c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2edf4: 0x1 [cantunwind]

0x2ee34: @0xaef68
  Personality routine: 0x12840

0x2ee78: 0x1 [cantunwind]

0x2ee8c: @0xaef84
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2eef4: @0xaef90
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2ef50: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2ef90: @0xaef9c
  Personality routine: 0x12840

0x2f028: @0xaefc4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xcd pop {r4, r6, r7, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2f13c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x2f150: @0xaefd0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2f1dc: 0x1 [cantunwind]

0x2f21c: @0xaefdc
  Personality routine: 0x12840

0x2f27c: @0xaeffc
  Personality routine: 0x12840

0x2f2e0: 0x1 [cantunwind]

0x2f4e8: @0xaf01c
  Personality routine: 0x12840

0x2f598: @0xaf048
  Personality routine: 0x12840

0x2f63c: @0xaf078
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2f660: @0xaf084
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2f6c4: 0x1 [cantunwind]

0x2f700: @0xaf090
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2f740: 0x1 [cantunwind]

0x2f838: @0xaf09c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2f884: @0xaf0a8
  Personality routine: 0x12840

0x2f8b4: @0xaf0c8
  Personality routine: 0x12840

0x2f960: 0x1 [cantunwind]

0x2f9ac: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x2fb6c: 0x1 [cantunwind]

0x2fbe0: @0xaf0ec
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2fc9c: 0x1 [cantunwind]

0x2fd50: @0xaf0f8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2fe0c: 0x1 [cantunwind]

0x2fe4c: @0xaf104
  Personality routine: 0x12840

0x2fe90: @0xaf120
  Personality routine: 0x12840

0x2fed8: @0xaf13c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2ff64: 0x1 [cantunwind]

0x2ffa4: @0xaf148
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x2ffe0: @0xaf154
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30014: @0xaf160
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x300a0: 0x1 [cantunwind]

0x300e4: @0xaf16c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30170: 0x1 [cantunwind]

0x301b0: @0xaf178
  Personality routine: 0x12840

0x301f4: @0xaf194
  Personality routine: 0x12840

0x3023c: @0xaf1b0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x302f8: 0x1 [cantunwind]

0x3036c: @0xaf1bc
  Personality routine: 0x12840

0x303f8: 0x1 [cantunwind]

0x3046c: @0xaf1dc
  Personality routine: 0x12840

0x304ec: @0xaf1fc
  Personality routine: 0x12840

0x30578: 0x1 [cantunwind]

0x3061c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x307b8: @0xaf21c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x30810: @0xaf228
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x30868: @0xaf234
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3089c: @0xaf240
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x308d0: @0xaf24c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30924: @0xaf258
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30978: 0x1 [cantunwind]

0x309a0: @0xaf264
  Personality routine: 0x12840

0x30a7c: @0xaf298
  Personality routine: 0x12840

0x30b84: @0xaf2cc
  Personality routine: 0x12840

0x30bb4: @0xaf2e8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30d14: 0x1 [cantunwind]

0x30d70: @0xaf2f4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30d9c: 0x1 [cantunwind]

0x30db8: @0xaf300
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30de8: 0x1 [cantunwind]

0x30e04: @0xaf30c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30e34: 0x1 [cantunwind]

0x30e50: @0xaf318
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x30e80: @0xaf324
  Compact model index: 1
  0x9b      vsp = r11
  0x49      vsp = vsp - 40
  0xc9 0x83 pop {D8-D11}
  0x84 0x83 pop {r4, r5, r11, r14}

0x30ee8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x30f7c: @0xaf330
  Personality routine: 0x12840

0x31038: 0x1 [cantunwind]

0x3115c: @0xaf354
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3123c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x31244: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x312a0: @0xaf360
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x312f4: 0x1 [cantunwind]

0x31344: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x31688: @0xaf36c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x316d4: @0xaf378
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x31720: @0xaf384
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31754: @0xaf390
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31788: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x318e8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x318f0: @0xaf39c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31aec: 0x1 [cantunwind]

0x31b48: @0xaf3a8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31b74: 0x1 [cantunwind]

0x31b90: @0xaf3b4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31bc0: 0x1 [cantunwind]

0x31bdc: @0xaf3c0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31c0c: 0x1 [cantunwind]

0x31c28: @0xaf3cc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31c58: 0x1 [cantunwind]

0x31c74: @0xaf3d8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31ca4: 0x1 [cantunwind]

0x31cc0: @0xaf3e4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31cf0: 0x1 [cantunwind]

0x31d0c: @0xaf3f0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31d3c: 0x1 [cantunwind]

0x31d4c: @0xaf3fc
  Personality routine: 0x12840

0x31d80: @0xaf418
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x31e34: @0xaf424
  Personality routine: 0x12840

0x31ef0: 0x1 [cantunwind]

0x32014: @0xaf448
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3207c: @0xaf454
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32114: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3211c: @0xaf460
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x32168: @0xaf46c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x321c0: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x321d8: 0x1 [cantunwind]

0x32228: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x32598: @0xaf478
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32630: @0xaf484
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3267c: @0xaf490
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x326c8: @0xaf49c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x326fc: @0xaf4a8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32730: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x32898: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x328a0: @0xaf4b4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x3290c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x32a20: @0xaf4c0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32c1c: 0x1 [cantunwind]

0x32c78: @0xaf4cc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32ca4: 0x1 [cantunwind]

0x32cc0: @0xaf4d8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32cf0: 0x1 [cantunwind]

0x32d0c: @0xaf4e4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32d3c: 0x1 [cantunwind]

0x32d58: @0xaf4f0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32d88: 0x1 [cantunwind]

0x32da4: @0xaf4fc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32dd4: 0x1 [cantunwind]

0x32df0: @0xaf508
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32e20: 0x1 [cantunwind]

0x32e3c: @0xaf514
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x32e6c: 0x1 [cantunwind]

0x32e7c: @0xaf520
  Personality routine: 0x12840

0x32eb0: 0x1 [cantunwind]

0x32f7c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x33144: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x33194: @0xaf53c
  Personality routine: 0x12840

0x33204: 0x1 [cantunwind]

0x332f0: @0xaf558
  Compact model index: 1
  0x9b      vsp = r11
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x33874: @0xaf564
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x338cc: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x33c5c: @0xaf570
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x33cc8: 0x1 [cantunwind]

0x33cd8: @0xaf57c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x33d24: @0xaf588
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x33d58: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x33d70: @0xaf594
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x33e98: 0x1 [cantunwind]

0x33ef4: @0xaf5a0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x33f20: 0x1 [cantunwind]

0x33f3c: @0xaf5ac
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x33f6c: 0x1 [cantunwind]

0x33f7c: @0xaf5b8
  Personality routine: 0x12840

0x33fb0: @0xaf5d4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x34008: 0x1 [cantunwind]

0x34068: @0xaf5e0
  Personality routine: 0x12840

0x341cc: @0xaf608
  Personality routine: 0x12840

0x342d0: @0xaf628
  Personality routine: 0x12840

0x345d4: @0xaf678
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x346b4: 0x1 [cantunwind]

0x3477c: @0xaf684
  Personality routine: 0x12840

0x348a4: @0xaf6a0
  Personality routine: 0x12840

0x348e0: @0xaf6bc
  Personality routine: 0x12840

0x3495c: 0x1 [cantunwind]

0x349c8: @0xaf6dc
  Personality routine: 0x12840

0x34a8c: @0xaf704
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x34b04: 0x1 [cantunwind]

0x34b60: @0xaf710
  Personality routine: 0x12840

0x34c4c: @0xaf73c
  Personality routine: 0x12840

0x34d48: @0xaf760
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x34dcc: 0x1 [cantunwind]

0x34ed8: @0xaf76c
  Personality routine: 0x12840

0x34f08: 0x1 [cantunwind]

0x34f20: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x34f68: @0xaf78c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3502c: 0x1 [cantunwind]

0x35090: @0xaf798
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x350bc: 0x1 [cantunwind]

0x354e4: @0xaf7a4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x35650: 0x1 [cantunwind]

0x356dc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x35750: 0x1 [cantunwind]

0x35778: @0xaf7b0
  Personality routine: 0x12840

0x35820: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x358c0: 0x1 [cantunwind]

0x35900: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x359a0: @0xaf7d8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x35a04: 0x1 [cantunwind]

0x35a2c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x35a9c: @0xaf7e4
  Personality routine: 0x12840

0x35b4c: @0xaf80c
  Personality routine: 0x12840

0x35c00: @0xaf834
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x35c40: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x35c68: @0xaf840
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x35ce8: @0xaf84c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x35d58: @0xaf858
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x35d84: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x35d9c: @0xaf864
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x35df0: @0xaf870
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x35e44: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x35ff0: @0xaf87c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x36024: @0xaf888
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36060: @0xaf894
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x360b8: @0xaf8a0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36100: @0xaf8ac
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3616c: @0xaf8b8
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x361e4: @0xaf8c4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x36258: @0xaf8d0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x36304: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3630c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3632c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x36334: @0xaf8dc
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36394: @0xaf8e8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x363cc: @0xaf8f4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x36418: @0xaf900
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3644c: @0xaf90c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x364c4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x364fc: @0xaf918
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36524: 0x1 [cantunwind]

0x3659c: @0xaf924
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x36604: 0x1 [cantunwind]

0x36664: @0xaf930
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x366c8: @0xaf93c
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36748: @0xaf948
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x367b0: 0x1 [cantunwind]

0x36830: @0xaf954
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x368a8: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x36994: @0xaf960
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x369e8: @0xaf96c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36a1c: @0xaf978
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x36a60: @0xaf984
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36aa0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x36ac8: @0xaf990
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x36b5c: @0xaf99c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36be4: @0xaf9a8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x36c28: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x36c40: @0xaf9b4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x36cc0: @0xaf9c0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x36d2c: @0xaf9cc
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x36da0: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x36e20: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x36ed8: @0xaf9d8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x36f0c: @0xaf9e4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36f44: @0xaf9f0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x36fac: @0xaf9fc
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x37030: @0xafa08
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37088: @0xafa14
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x370f0: @0xafa20
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37180: @0xafa2c
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3720c: @0xafa38
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37294: @0xafa44
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x37340: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x37348: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x37368: @0xafa50
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x373c0: @0xafa5c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3741c: @0xafa68
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x37460: @0xafa74
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x374d8: @0xafa80
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x37568: @0xafa8c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x37610: @0xafa98
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37684: @0xafaa4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x376b8: @0xafab0
  Personality routine: 0x12840

0x376ec: 0x1 [cantunwind]

0x37784: @0xafad0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x377f4: 0x1 [cantunwind]

0x37854: @0xafadc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x378bc: @0xafae8
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37940: @0xafaf4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x379ac: 0x1 [cantunwind]

0x37a28: @0xafb00
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x37a9c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x37b80: @0xafb0c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x37bd8: @0xafb18
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37c14: @0xafb24
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x37c5c: @0xafb30
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37cc0: @0xafb3c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x37d00: @0xafb48
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37d64: @0xafb54
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x37dcc: @0xafb60
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x37e58: @0xafb6c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x37efc: @0xafb78
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x37f84: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3802c: @0xafb84
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x38088: @0xafb90
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x380e4: 0x1 [cantunwind]

0x38380: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x38388: @0xafb9c
  Personality routine: 0x12840

0x3839c: @0xafbb4
  Personality routine: 0x12840

0x383b0: @0xafbcc
  Personality routine: 0x12840

0x383c8: @0xafbe8
  Personality routine: 0x12840

0x383e0: @0xafc04
  Personality routine: 0x12840

0x383f8: 0x1 [cantunwind]

0x38400: @0xafc20
  Personality routine: 0x12840

0x38450: @0xafc3c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x384dc: 0x1 [cantunwind]

0x38520: @0xafc48
  Personality routine: 0x12840

0x3863c: @0xafc78
  Personality routine: 0x12840

0x3876c: @0xafca4
  Personality routine: 0x12840

0x387c8: @0xafcc0
  Personality routine: 0x12840

0x38824: 0x1 [cantunwind]

0x38e48: @0xafcdc
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x38ed0: 0x1 [cantunwind]

0x3902c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x392bc: @0xafd04
  Personality routine: 0x12840

0x3935c: @0xafd28
  Personality routine: 0x12840

0x39578: @0xafd4c
  Personality routine: 0x12840

0x396b4: @0xafd7c
  Personality routine: 0x12840

0x39878: @0xafda8
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x398f8: @0xafdb4
  Personality routine: 0x12840

0x399d0: @0xafddc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x39a34: @0xafde8
  Personality routine: 0x12840

0x39c3c: @0xafe20
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x39ca4: @0xafe2c
  Personality routine: 0x12840

0x39eec: @0xafe74
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x39f50: @0xafe80
  Personality routine: 0x12840

0x3a1f8: @0xafec0
  Personality routine: 0x12840

0x3a438: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3a43c: @0xaff08
  Personality routine: 0x12840

0x3a4cc: @0xaff28
  Personality routine: 0x12840

0x3a594: @0xaff4c
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x3a608: @0xaff58
  Personality routine: 0x12840

0x3a674: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3a694: @0xaff74
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x3a6f8: @0xaff80
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3a72c: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x3a8e4: @0xaff8c
  Personality routine: 0x12840

0x3a9d4: @0xaffb4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3aa2c: @0xaffc0
  Personality routine: 0x12840

0x3ab18: @0xaffe8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3ab4c: @0xafff4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3ab90: @0xb0000
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3ac2c: @0xb000c
  Personality routine: 0x12840

0x3acf0: @0xafce8
  Personality routine: 0x12840

0x3ad0c: 0x1 [cantunwind]

0x3ad30: @0xb0034
  Personality routine: 0x12840

0x3ad98: @0xb0050
  Personality routine: 0x12840

0x3add4: @0xb006c
  Personality routine: 0x12840

0x3ae24: @0xb0088
  Personality routine: 0x12840

0x3ae78: @0xb00b0
  Personality routine: 0x12840

0x3b024: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3b078: 0x1 [cantunwind]

0x3b0b8: @0xb00dc
  Personality routine: 0x12840

0x3b408: @0xb0134
  Personality routine: 0x12840

0x3b6b0: 0x1 [cantunwind]

0x3b774: @0xb0174
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3b7fc: 0x1 [cantunwind]

0x3b820: @0xb0180
  Personality routine: 0x12840

0x3b87c: @0xb019c
  Personality routine: 0x12840

0x3b918: @0xb01bc
  Personality routine: 0x12840

0x3b9ac: @0xb01d8
  Personality routine: 0x12840

0x3ba38: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3ba5c: @0xb01f4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3baa0: @0xb0200
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3bb08: @0xb020c
  Personality routine: 0x12840

0x3bb5c: 0x1 [cantunwind]

0x3bb70: @0xb0228
  Personality routine: 0x12840

0x3be74: @0xb0274
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3bf50: 0x809b46af
  Compact model index: 0
  0x9b      vsp = r11
  0x46      vsp = vsp - 28
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0x3c044: @0xb0280
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3c114: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3c188: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3c18c: @0xb028c
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x3c288: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3c338: @0xb0298
  Personality routine: 0x12840

0x3c3d0: 0x1 [cantunwind]

0x3c3e0: @0xb02b8
  Personality routine: 0x12840

0x3c468: @0xb02d8
  Personality routine: 0x12840

0x3c4e8: @0xb02fc
  Personality routine: 0x12840

0x3c558: 0x1 [cantunwind]

0x3c588: @0xb031c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3c5ec: 0x1 [cantunwind]

0x3c674: @0xb0328
  Personality routine: 0x12840

0x3c9bc: 0x1 [cantunwind]

0x3cacc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3cadc: @0xb037c
  Personality routine: 0x12840

0x3cb40: @0xb039c
  Personality routine: 0x12840

0x3cb8c: 0x1 [cantunwind]

0x3cbd4: @0xb03bc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3cbf8: @0xb03c8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3cc5c: @0xb03d4
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3cc80: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3cc98: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3cc9c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3ccb4: @0xb03e0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3cd40: @0xb03ec
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3cd58: @0xb03f8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3cd70: 0x1 [cantunwind]

0x3cdac: @0xb0404
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3ce2c: @0xb0410
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3ceac: @0xb041c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3cf2c: 0x1 [cantunwind]

0x3cf80: @0xb0428
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3d000: 0x1 [cantunwind]

0x3d1f4: @0xb0434
  Personality routine: 0x12840

0x3d240: 0x1 [cantunwind]

0x3d254: @0xb0450
  Personality routine: 0x12840

0x3d2b4: 0x1 [cantunwind]

0x3d334: @0xb0470
  Personality routine: 0x12840

0x3d4e0: 0x1 [cantunwind]

0x3db2c: @0xb0494
  Personality routine: 0x12840

0x3db40: 0x1 [cantunwind]

0x3db64: @0xb04b0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3dc08: 0x1 [cantunwind]

0x3dc4c: @0xb04bc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3dcec: @0xb04c8
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3dd18: 0x1 [cantunwind]

0x3def4: @0xb04d4
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3df20: 0x1 [cantunwind]

0x3e1b0: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3e20c: @0xb04e0
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e254: @0xb04ec
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xdf pop {r4, r5, r6, r7, r8, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e304: @0xb04f8
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e37c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3e39c: 0x1 [cantunwind]

0x3e3ac: @0xb0504
  Personality routine: 0x12840

0x3e3e4: 0x1 [cantunwind]

0x3e408: @0xb0524
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e4c8: @0xb0530
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e588: @0xb053c
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e624: 0x1 [cantunwind]

0x3e62c: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3e650: @0xb0548
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e728: @0xb0554
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e7a0: @0xb0560
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3e854: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3e8f0: @0xb056c
  Personality routine: 0x12840

0x3ece4: @0xb0630
  Personality routine: 0x12840

0x3f288: @0xb06fc
  Personality routine: 0x12840

0x3f6ac: @0xb07c4
  Personality routine: 0x12840

0x3f7ac: @0xb0800
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x3f824: @0xb080c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3f8b4: 0x1 [cantunwind]

0x3f930: @0xb0818
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3f95c: 0x1 [cantunwind]

0x3f968: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x3f970: @0xb0824
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x3fa00: 0x1 [cantunwind]

0x3fa40: @0xb0830
  Personality routine: 0x12840

0x3fae4: 0x1 [cantunwind]

0x3faf8: 0x809b8480
  Compact model index: 0
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}

0x3fb20: @0xb0854
  Personality routine: 0x12840

0x3fbd4: @0xb0874
  Personality routine: 0x12840

0x40224: @0xb092c
  Personality routine: 0x12840

0x402bc: @0xb0948
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x40388: 0x1 [cantunwind]

0x403b4: @0xb0954
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x403e0: 0x1 [cantunwind]

0x40400: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x40408: 0x1 [cantunwind]

0x40440: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x40468: @0xb0960
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x40490: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x404b8: @0xb096c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x40518: @0xb0978
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0xc7 pop {r4, r5, r6, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x405a0: @0xb0984
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x405d8: @0xb0990
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0x83 pop {r4, r5, r11, r14}
  0xb0      finish
  0xb0      finish

0x4062c: @0xb099c
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x4069c: @0xb09a8
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x40718: @0xb09b4
  Compact model index: 1
  0x9b      vsp = r11
  0x45      vsp = vsp - 24
  0x84 0xbf pop {r4, r5, r6, r7, r8, r9, r11, r14}
  0xb0      finish
  0xb0      finish

0x407d8: @0xb09c0
  Compact model index: 1
  0x9b      vsp = r11
  0x43      vsp = vsp - 16
  0x84 0x8f pop {r4, r5, r6, r7, r11, r14}
  0xb0      finish
  0xb0      finish

0x40890: @0xb09cc
  Compact model index: 1
  0x9b      vsp = r11
  0x41      vsp = vsp - 8
  0x84 0xc1 pop {r4, r10, r11, r14}
  0xb0      finish
  0xb0      finish

0x40900: 0x1 [cantunwind]

0x40904: @0xb09d8
  Compact model index: 1
  0x9b      vsp = r11
  0x84 0x80 pop {r11, r14}
  0x00      vsp = vsp + 4
  0xb0      finish
  0xb0      finish

0x4093c: 0x1 [cantunwind]

0x40944: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x4096e: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x40a08: @0xb09e4
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x40af0: @0xb09f0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x40c00: @0xb09fc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x40cec: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x40d04: @0xb0a08
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x419c8: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x41ac8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x41af0: @0xb0a14
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x421f0: @0xb0a20
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x423ec: @0xb0a2c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x42478: @0xb0a38
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x42504: @0xb0a44
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x429a8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x42a80: @0xb0a50
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x42b60: @0xb0a5c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x42c78: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x42ce4: @0xb0a68
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x42d42: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x42d54: @0xb0a74
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x42ea4: @0xb0a80
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x431f8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x43208: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x43280: @0xb0a8c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x432fc: @0xb0a98
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4332c: @0xb0aa4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x43474: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x434b0: @0xb0ab0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x43c14: @0xb0abc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x43c3c: @0xb0ac8
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x43d10: @0xb0ad4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x43f74: @0xb0ae0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x44088: @0xb0aec
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4412c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x44138: @0xb0af8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x4424c: @0xb0b04
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x44378: @0xb0b10
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x443d4: @0xb0b1c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x444e8: @0xb0b28
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x44770: @0xb0b34
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4481c: @0xb0b40
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x44842: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x4487c: @0xb0b4c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x44a90: @0xb0b58
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x44ae6: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x44af4: @0xb0b64
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x44b80: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x44b8e: @0xb0b70
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x44bac: @0xb0b7c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x44d08: @0xb0b88
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x44d98: @0xb0b94
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x44f14: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x44f18: @0xb0ba0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x44f90: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x44faa: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x44fae: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x44fb8: @0xb0bac
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x4506a: @0xb0bb8
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x45146: @0xb0bc4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x451ee: @0xb0bd0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x45220: @0xb0bdc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4528c: @0xb0be8
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4536c: @0xb0bf4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x453a8: @0xb0c00
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x45470: @0xb0c0c
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x457cc: @0xb0c1c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x46040: @0xb0c28
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x464f4: @0xb0c34
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x468e4: @0xb0c40
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x46c78: @0xb0c4c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x46d1c: @0xb0c58
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x470cc: @0xb0c64
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x47574: @0xb0c70
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4b3e0: @0xb0c7c
  Compact model index: 1
  0x97      vsp = r7
  0x4f      vsp = vsp - 64
  0xc9 0x83 pop {D8-D11}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x4b6f4: @0xb0c8c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x4b716: @0xb0c98
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x4b738: @0xb0ca4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4c130: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x4c194: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x4c20c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x4c3fa: @0xb0cb0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4c4c0: @0xb0cbc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4c5bc: @0xb0cc8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4c8b0: @0xb0cd4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4cc50: @0xb0ce0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4cde0: @0xb0cec
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4d0a8: @0xb0cf8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4d2dc: @0xb0d04
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4d414: @0xb0d10
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4d830: @0xb0d1c
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4d968: @0xb0d28
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4dd6c: @0xb0d34
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4e104: @0xb0d40
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4e670: @0xb0d4c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4e7bc: @0xb0d58
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4f4ac: @0xb0d64
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x4f5f8: @0xb0d70
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x503f8: @0xb0d7c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x50544: @0xb0d88
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x514bc: @0xb0d94
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x51550: @0xb0da0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x51664: @0xb0dac
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x51b80: @0xb0db8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x521ec: @0xb0dc4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x52210: @0xb0dd0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x52244: @0xb0ddc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x52354: @0xb0de8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x52498: @0xb0df4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x525c8: @0xb0e00
  Compact model index: 1
  0x97      vsp = r7
  0x55      vsp = vsp - 88
  0xc9 0x86 pop {D8-D14}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x52b7c: @0xb0e10
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x52c34: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x52c5c: @0xb0e1c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x52c80: @0xb0e28
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x52cb4: @0xb0e34
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x52dc4: @0xb0e40
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x52f08: @0xb0e4c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x52f2a: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x52f70: @0xb0e58
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x52f94: @0xb0e64
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x52fc8: @0xb0e70
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x530dc: @0xb0e7c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x532a0: @0xb0e88
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x53390: @0xb0e94
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x533b4: @0xb0ea0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x533e8: @0xb0eac
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x534fc: @0xb0eb8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x536c4: @0xb0ec4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x53f78: @0xb0ed0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5406c: @0xb0edc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x54090: @0xb0ee8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x540c4: @0xb0ef4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x541d8: @0xb0f00
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x54468: @0xb0f0c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x54ef0: @0xb0f18
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5509c: @0xb0f24
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x55968: @0xb0f30
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x55af8: @0xb0f3c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x55c54: @0xb0f48
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x55da0: @0xb0f54
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5693c: @0xb0f60
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x57810: @0xb0f6c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x587f4: @0xb0f78
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x599bc: @0xb0f84
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x59a50: @0xb0f90
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5a068: @0xb0f9c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5a7b0: @0xb0fa8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5afe4: @0xb0fb4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5baa0: @0xb0fc0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5c2b8: @0xb0fcc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5cba0: @0xb0fd8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5d24c: @0xb0fe4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5da60: @0xb0ff0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5e354: @0xb0ffc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5ee90: @0xb1008
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x5f748: @0xb1014
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x6011c: @0xb1020
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x60140: @0xb102c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x60174: @0xb1038
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x60288: @0xb1044
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x60448: @0xb1050
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x60578: @0xb105c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x60654: @0xb1068
  Compact model index: 1
  0x97      vsp = r7
  0x55      vsp = vsp - 88
  0xc9 0x86 pop {D8-D14}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x6213c: @0xb1078
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x62c44: @0xb1084
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x638a8: @0xb1090
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x6491c: @0xb10a0
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x6584c: @0xb10b0
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x66484: @0xb10c0
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x66fa0: @0xb10d0
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x67a58: @0xb10e0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x67be8: @0xb10ec
  Compact model index: 1
  0x97      vsp = r7
  0x53      vsp = vsp - 80
  0xc9 0x85 pop {D8-D13}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x6cbb4: @0xb10fc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x6cd60: @0xb1108
  Compact model index: 1
  0x97      vsp = r7
  0x49      vsp = vsp - 40
  0xc9 0x80 pop {D8}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x6d104: @0xb1118
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x6d250: @0xb1124
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x6df38: @0xb1130
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x6e90c: @0xb113c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x6f2e8: @0xb1148
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x6fc74: @0xb1154
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x705e0: @0xb1160
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x70ed8: @0xb116c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x71814: @0xb1178
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7210c: @0xb1184
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x72a00: @0xb1190
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x72b4c: @0xb119c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x73a98: @0xb11a8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x74de4: @0xb11b4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x75070: @0xb11c0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x761f0: @0xb11cc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7631c: @0xb11d8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x78008: @0xb11e4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7809c: @0xb11f0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x784c0: @0xb11fc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7890c: @0xb1208
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x79060: @0xb1214
  Compact model index: 1
  0x97      vsp = r7
  0x4f      vsp = vsp - 64
  0xc9 0x83 pop {D8-D11}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7985c: @0xb1224
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7993c: @0xb1230
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x79960: @0xb123c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x79994: @0xb1248
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x79aa8: @0xb1254
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x79c60: @0xb1260
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x79d34: @0xb126c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x79d58: @0xb1278
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x79d8c: @0xb1284
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x79ea0: @0xb1290
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7a05c: @0xb129c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7a144: @0xb12a8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7a1bc: @0xb12b4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7a248: @0xb12c0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7a3cc: @0xb12cc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7a444: @0xb12d8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7a4d0: @0xb12e4
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7a730: @0xb12f0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7a8e4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x7a970: @0xb12fc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7b068: @0xb1308
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7b760: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x7b794: @0xb1314
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x7b88a: @0xb1320
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7b9a0: @0xb132c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7bb94: @0xb1338
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7bca4: @0xb1344
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7bda0: @0xb1350
  Compact model index: 1
  0x97      vsp = r7
  0x51      vsp = vsp - 72
  0xc9 0x87 pop {D8-D15}
  0x84 0x0d pop {r4, r6, r7, r14}

0x7c284: @0xb135c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7c444: @0xb1368
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7c528: @0xb1374
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7c65c: @0xb1384
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7c800: @0xb1390
  Compact model index: 1
  0x97      vsp = r7
  0x4f      vsp = vsp - 64
  0xc9 0x83 pop {D8-D11}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7cc30: @0xb13a0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0xc9 0x80 pop {D8}
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x7cd8c: @0xb13b0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7ce08: @0xb13bc
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7cf00: @0xb13cc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7cfd8: @0xb13d8
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7d20c: @0xb13e4
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7d3b0: @0xb13f4
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7d584: @0xb1400
  Compact model index: 1
  0x97      vsp = r7
  0x4f      vsp = vsp - 64
  0xc9 0x83 pop {D8-D11}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x7ddbc: @0xb1410
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7e0c0: @0xb141c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7ea84: @0xb1428
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x7f250: @0xb1434
  Compact model index: 1
  0x97      vsp = r7
  0x4d      vsp = vsp - 56
  0xc9 0x82 pop {D8-D10}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x80180: @0xb1444
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x80d94: @0xb1450
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x813f4: @0xb1460
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x81be4: @0xb1470
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x81d20: @0xb147c
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x81e78: @0xb1488
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x82058: @0xb1494
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x82130: @0xb14a0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x82270: @0xb14ac
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x824c0: @0xb14b8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x826e0: @0xb14c4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x827ac: @0xb14d0
  Compact model index: 1
  0x97      vsp = r7
  0x57      vsp = vsp - 96
  0xc9 0x87 pop {D8-D15}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x82974: @0xb14e0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x82b1c: @0xb14ec
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x83544: @0xb14fc
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x836d4: @0xb1508
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x837bc: @0xb1514
  Compact model index: 1
  0x97      vsp = r7
  0x49      vsp = vsp - 40
  0xc9 0x80 pop {D8}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x83960: @0xb1524
  Compact model index: 1
  0x97      vsp = r7
  0x53      vsp = vsp - 80
  0xc9 0x85 pop {D8-D13}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x85ac0: @0xb1534
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x85be4: @0xb1544
  Compact model index: 1
  0x97      vsp = r7
  0x51      vsp = vsp - 72
  0xc9 0x84 pop {D8-D12}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x86ce0: @0xb1554
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x86e42: @0xb1560
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x87080: @0xb156c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x873e8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x87460: @0xb1578
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x87888: @0xb1584
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x887cc: @0xb1590
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x89594: @0xb159c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x89dc4: @0xb15a8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x89de4: @0xb15b4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x89e1c: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x89eb0: @0xb15c0
  Compact model index: 1
  0x97      vsp = r7
  0x4f      vsp = vsp - 64
  0xc9 0x83 pop {D8-D11}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8a470: @0xb15d0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x8a638: @0xb15dc
  Compact model index: 1
  0x97      vsp = r7
  0x51      vsp = vsp - 72
  0xc9 0x84 pop {D8-D12}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8a988: @0xb15ec
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8ac1c: @0xb15f8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8b0c0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x8b0d0: @0xb1604
  Compact model index: 1
  0x97      vsp = r7
  0x55      vsp = vsp - 88
  0xc9 0x87 pop {D8-D15}
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x8b3f0: @0xb1614
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8b5f0: @0xb1620
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8ba34: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x8ba40: @0xb162c
  Compact model index: 1
  0x97      vsp = r7
  0x57      vsp = vsp - 96
  0xc9 0x87 pop {D8-D15}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8bcf0: @0xb163c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8c148: @0xb1648
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8c6e0: @0xb1654
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8ccd8: @0xb1660
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8dfd6: @0xb166c
  Compact model index: 1
  0x97      vsp = r7
  0x4f      vsp = vsp - 64
  0xc9 0x83 pop {D8-D11}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8e220: @0xb167c
  Compact model index: 1
  0x97      vsp = r7
  0x53      vsp = vsp - 80
  0xc9 0x85 pop {D8-D13}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8efec: @0xb168c
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8f13c: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x8f1f4: @0xb169c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8f25e: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x8f266: @0xb16a8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8f2ce: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x8f2ec: @0xb16b4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x8f30c: @0xb16c0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8f380: @0xb16cc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8fa70: @0xb16d8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8fba4: @0xb16e4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8fd54: @0xb16f0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8fda4: @0xb16fc
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8fe10: @0xb1708
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x8fe88: @0xb1714
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9011c: @0xb1720
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90478: @0xb172c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90588: @0xb1738
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x905e8: @0xb1744
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9066c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x906a0: @0xb1750
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x906f8: @0xb175c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90780: @0xb1768
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9086c: @0xb1774
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x90a2c: @0xb1784
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90af8: @0xb1790
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90b7c: @0xb179c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90c48: @0xb17a8
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90d60: @0xb17b4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x90d9c: @0xb17c0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90e64: @0xb17cc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90ece: @0xb17d8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90f32: @0xb17e4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x90fcc: @0xb17f0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x910a4: @0xb17fc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x911bc: @0xb1808
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9127c: @0xb1814
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x913fc: @0xb1820
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x915c4: @0xb182c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x916c8: @0xb1838
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x917e4: @0xb1844
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x918e0: @0xb1850
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x91a08: @0xb185c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x91c00: @0xb1868
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x91d48: @0xb1874
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x91de4: @0xb1880
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9210c: @0xb188c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x92170: @0xb1898
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x921fc: @0xb18a4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x92254: @0xb18b0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x922dc: @0xb18bc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x92368: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x92380: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x923ac: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x923e4: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x92402: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x92414: @0xb18c8
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x92464: @0xb18d4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x924b4: @0xb18e0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x92500: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9252c: @0xb18ec
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x92608: @0xb18f8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9273c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x92754: @0xb1904
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x927f0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x927fc: @0xb1910
  Compact model index: 1
  0x97      vsp = r7
  0x4d      vsp = vsp - 56
  0xc9 0x82 pop {D8-D10}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x92ea0: @0xb1920
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x92ef4: @0xb192c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x92f64: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x92f8c: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x92ff8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x93004: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x93064: @0xb1938
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x930cc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x93110: @0xb1944
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9317c: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x931b8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x93200: @0xb1950
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9324c: @0xb195c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x932a4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x932d4: @0xb1968
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9333c: @0xb1974
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x933c4: @0xb1980
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x93dc8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x93e60: @0xb198c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x93e8e: @0xb1998
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x93ee0: @0xb19a4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x93f36: @0xb19b0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x93fba: @0xb19bc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9403e: @0xb19c8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x940f4: @0xb19d4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x94158: @0xb19e0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x941e6: @0xb19ec
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x94268: @0xb19f8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x94344: @0xb1a04
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x94462: @0xb1a10
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x945d6: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x94662: @0xb1a1c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9473e: @0xb1a28
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x947a2: @0xb1a34
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x94838: @0xb1a40
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x949c8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x949e0: @0xb1a4c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x94f78: @0xb1a58
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x94fcc: @0xb1a64
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9507c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x95094: @0xb1a70
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x95708: @0xb1a80
  Compact model index: 1
  0x97      vsp = r7
  0x4b      vsp = vsp - 48
  0xc9 0x81 pop {D8-D9}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x95e24: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x95e50: @0xb1a90
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x95f00: @0xb1a9c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x95ff0: @0xb1aa8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x96030: @0xb1ab4
  Compact model index: 1
  0x97      vsp = r7
  0x47      vsp = vsp - 32
  0xc9 0x83 pop {D8-D11}
  0x84 0x08 pop {r7, r14}

0x960c0: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x961d0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x961de: @0xb1ac0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x963e8: @0xb1acc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x965c0: @0xb1ad8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x97158: @0xb1ae4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x976dc: @0xb1af0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x97774: @0xb1afc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x97818: @0xb1b08
  Compact model index: 1
  0x97      vsp = r7
  0x4d      vsp = vsp - 56
  0xc9 0x82 pop {D8-D10}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x97988: @0xb1b18
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x97a6c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x97aa4: @0xb1b24
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x97b78: @0xb1b30
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x97cec: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x97d04: @0xb1b3c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x97ee8: @0xb1b48
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x980ba: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x980c8: @0xb1b54
  Compact model index: 1
  0x97      vsp = r7
  0x4d      vsp = vsp - 56
  0xc9 0x82 pop {D8-D10}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x98c0c: @0xb1b64
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x99978: @0xb1b70
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x99af0: @0xb1b7c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x99b74: @0xb1b88
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0xc9 0x80 pop {D8}
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x99c04: @0xb1b98
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x99c64: @0xb1ba4
  Compact model index: 1
  0x97      vsp = r7
  0x47      vsp = vsp - 32
  0xc9 0x80 pop {D8}
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x99d50: @0xb1bb4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x99dc8: @0xb1bc0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x99f80: @0xb1bcc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9a2a4: @0xb1bd8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9a484: @0xb1be4
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9a674: @0xb1bf0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9a6cc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9b53a: @0xb1bfc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9b58c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9b5a0: @0xb1c08
  Compact model index: 1
  0x97      vsp = r7
  0x4d      vsp = vsp - 56
  0xc9 0x82 pop {D8-D10}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9d314: @0xb1c18
  Compact model index: 1
  0x97      vsp = r7
  0x4d      vsp = vsp - 56
  0xc9 0x82 pop {D8-D10}
  0x00      vsp = vsp + 4
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9d9e0: @0xb1c28
  Compact model index: 1
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}
  0x01      vsp = vsp + 8
  0xb0      finish
  0xb0      finish

0x9da34: @0xb1c34
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9dab8: @0xb1c40
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9db4c: @0xb1c4c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0x00      vsp = vsp + 4
  0xb0      finish

0x9dbe0: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9dbfc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9dc24: 0x1 [cantunwind]

0x9dc34: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9dc68: @0xb1c58
  Personality routine: 0x12840

0x9dc92: @0xb1c78
  Personality routine: 0x12840

0x9dca2: @0xb1c94
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9dcbe: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9dcc4: @0xb1ca0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9dd20: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9dd38: @0xb1cac
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9dd4a: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9dd50: @0xb1cb8
  Personality routine: 0x12840

0x9dda8: @0xb1cd8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9ddfc: @0xb1ce4
  Personality routine: 0x12840

0x9de6c: @0xb1d04
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9dee4: @0xb1d10
  Personality routine: 0x12840

0x9df24: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9df5c: @0xb1d30
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9dfb8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9dfd4: @0xb1d3c
  Personality routine: 0x12840

0x9e034: @0xb1d5c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9e0ac: @0xb1d68
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9e0d0: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9e0e0: @0xb1d74
  Personality routine: 0x12840

0x9e0f8: @0xb1d90
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9e140: @0xb1d9c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9e174: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9e1c4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9e1d8: @0xb1da8
  Personality routine: 0x12840

0x9e218: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9e244: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9e258: @0xb1dc4
  Personality routine: 0x12840

0x9e28c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9e2c4: @0xb1dec
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9e3dc: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9e3f0: @0xb1df8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9e6bc: @0xb1e04
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9e6f4: @0xb1e10
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9e710: @0xb1e1c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9e758: @0xb1e28
  Personality routine: 0x12840

0x9e8c4: @0xb1e8c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9e942: @0xb1e98
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9e96c: @0xb1ea4
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9e9d4: @0xb1eb0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9ea0c: @0xb1ebc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9ea34: @0xb1ec8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9ea68: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9ea88: @0xb1ed4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9eacc: @0xb1ee0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9eb84: @0xb1eec
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9ebb8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9ebd4: @0xb1ef8
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9ec94: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9ecb0: @0xb1f04
  Personality routine: 0x12840

0x9ecc4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9ecce: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9ed6e: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9ed7c: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9eda2: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9edb8: @0xb1f20
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9ee54: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9ee84: @0xb1f2c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9ee9c: @0xb1f38
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9eec0: @0xb1f44
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9eef4: @0xb1f50
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9ef5c: @0xb1f5c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9efac: @0xb1f68
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f194: @0xb1f74
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f238: @0xb1f80
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9f290: @0xb1f8c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f350: @0xb1f98
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f424: @0xb1fa4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9f482: @0xb1fb0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f630: @0xb1fbc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f66a: @0xb1fc8
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f6a0: @0xb1fd4
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f762: @0xb1fe0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f7dc: @0xb1fec
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f8dc: @0xb1ff8
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f926: @0xb2004
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9f956: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9f9d4: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9f9e4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9fa04: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9fa14: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9fa20: @0xb2010
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0x02      vsp = vsp + 12

0x9fa80: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0x9fae0: @0xb201c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9fbbc: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0x9fbd8: @0xb2028
  Personality routine: 0x12840

0x9fe3c: @0xb2048
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9fe62: @0xb2054
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9fe7c: @0xb2060
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9feda: @0xb206c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9fef2: @0xb2078
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9ff0a: @0xb2084
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0x9ff34: @0xb2090
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0x9ff6c: @0xb209c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0x9ff84: @0xb20a8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa04d8: @0xb20b4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa0532: @0xb20c0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa0564: @0xb20cc
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa0d68: @0xb20d8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa0d8a: @0xb20e4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa0da8: @0xb20f0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa114c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa1170: @0xb20fc
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa1260: @0xb2108
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa12da: @0xb2114
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa12fc: @0xb2120
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa135c: @0xb212c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa13e8: @0xb2138
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa144c: @0xb2144
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa14bc: @0xb2150
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa14dc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa14ea: @0xb215c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa1508: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa1516: @0xb2168
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa1548: @0xb2174
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa1588: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa158c: @0xb2180
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa16a8: @0xb218c
  Personality routine: 0x12840

0xa1990: @0xb21b0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa19c0: @0xb21bc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa1a04: @0xb21c8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa1a2c: @0xb21d4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa1a8c: @0xb21e0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa1bb0: @0xb21ec
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa1c10: @0xb21f8
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa1d08: @0xb2204
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa1d7c: @0xb2210
  Personality routine: 0x12840

0xa1fc0: @0xb223c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa1fe0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa1ffc: @0xb2248
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa2028: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa2036: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa203a: @0xb2254
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa2098: @0xb2260
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa20be: @0xb226c
  Personality routine: 0x12840

0xa20e4: @0xb2284
  Personality routine: 0x12840

0xa210a: @0xb229c
  Personality routine: 0x12840

0xa2130: @0xb22b4
  Personality routine: 0x12840

0xa2158: @0xb22cc
  Personality routine: 0x12840

0xa217e: @0xb22e4
  Personality routine: 0x12840

0xa21a4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa21e4: @0xb22fc
  Personality routine: 0x12840

0xa3590: @0xb2320
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa35d4: @0xb232c
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3998: @0xb2338
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa3a20: @0xb2344
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3a70: @0xb2350
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3ab4: @0xb235c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3af4: @0xb2368
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3c5c: @0xb2374
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3c9c: @0xb2380
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3d7c: @0xb238c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3dc0: @0xb2398
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa3dec: @0xb23a4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3e30: @0xb23b0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa3e64: @0xb23bc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa3e8c: @0xb23c8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa3eb8: @0xb23d4
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3f1c: @0xb23e0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa3f50: @0xb23ec
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa3fe0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa3fe4: @0xb23f8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa4014: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4018: @0xb2404
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa40c0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa40e0: @0xb2410
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa4184: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4188: @0xb241c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa422c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4230: @0xb2428
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa427c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4280: @0xb2434
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa42b0: @0xb2440
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa42d8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa42e0: @0xb244c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa43a0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa43a4: @0xb2458
  Personality routine: 0x12840

0xa4408: @0xb2470
  Personality routine: 0x12840

0xa448c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4490: @0xb248c
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa4554: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4558: @0xb2498
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa457c: @0xb24a4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa45c8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa45cc: @0xb24b0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa4630: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4634: @0xb24bc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa4670: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4674: @0xb24c8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa46d8: @0xb24d4
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa470c: @0xb24e0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa472c: @0xb24ec
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa4788: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa478c: @0xb24f8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa47d8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa47dc: @0xb2504
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa482e: @0xb2510
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa4870: @0xb251c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa48a0: @0xb2528
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa4978: @0xb2534
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa49a4: @0xb2540
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa4a28: @0xb254c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa4a44: @0xb2558
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa4a70: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa4a7e: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa4a84: @0xb2564
  Personality routine: 0x12840

0xa4ff4: @0xb2588
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa501c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5020: @0xb2594
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5046: @0xb25a0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa506c: @0xb25ac
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5098: @0xb25b8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa50be: @0xb25c4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa50e4: @0xb25d0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa510a: @0xb25dc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5130: @0xb25e8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5158: @0xb25f4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5180: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5184: @0xb2600
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa51ac: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa51b0: @0xb260c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa51d4: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa51e2: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa51e8: @0xb2618
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa520c: @0xb2624
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5230: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5234: @0xb2630
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa528c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5290: @0xb263c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa52d0: @0xb2648
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5330: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5334: @0xb2654
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5394: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5398: @0xb2660
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa53b8: @0xb266c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa53e8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa53ec: @0xb2678
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa5438: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa543c: @0xb2684
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa546c: @0xb2690
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa552c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5530: @0xb269c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5558: @0xb26a8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5580: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5584: @0xb26b4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa55fc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5600: @0xb26c0
  Personality routine: 0x12840

0xa5654: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5664: @0xb26d8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5688: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa568c: @0xb26e4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa56c4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa56c8: @0xb26f0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa5708: @0xb26fc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5778: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa5790: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5794: @0xb2708
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa57ec: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa57f0: @0xb2714
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa5830: @0xb2720
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa587c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5880: @0xb272c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa58c4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa58c8: @0xb2738
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa5924: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5928: @0xb2744
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa594e: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5952: @0xb2750
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa59b4: @0xb275c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa59e4: @0xb2768
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5a10: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5a14: @0xb2774
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5a40: @0xb2780
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5ab0: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa5ac8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5b9c: @0xb278c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5bf4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5bf8: @0xb2798
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5c12: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa5c20: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5c24: @0xb27a4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5c48: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa5c56: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5c64: @0xb27b0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5c94: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5ca0: @0xb27bc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5cdc: @0xb27c8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa5d98: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5d9c: @0xb27d4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa5de4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa5de8: @0xb27e0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa5ff8: @0xb27ec
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa6110: @0xb27f8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6136: @0xb2804
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa615c: @0xb2810
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6184: @0xb281c
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa623c: @0xb2828
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6278: @0xb2834
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa62b0: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa62b4: @0xb2840
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa62e4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa62f0: @0xb284c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6314: @0xb2858
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa63d8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa63dc: @0xb2864
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa6424: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa6428: @0xb2870
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6454: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa646c: @0xb287c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa64cc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa64d8: @0xb2888
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa651c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa6520: @0xb2894
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6540: @0xb28a0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa658c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa65a0: @0xb28ac
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6614: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa6620: @0xb28b8
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa6690: @0xb28c4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa66c8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa66cc: @0xb28d0
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa66f2: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa66fc: @0xb28dc
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0x70 pop {r8, r9, r10}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa67ac: @0xb28e8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa67f8: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa67fc: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa6830: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa6838: @0xb28f4
  Personality routine: 0x12840

0xa68e0: @0xb2910
  Personality routine: 0x12840

0xa6944: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa6948: @0xb2928
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa697e: @0xb2934
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa699e: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa69a2: @0xb2940
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa69be: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa69ce: @0xb294c
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa6a10: @0xb2958
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6a20: @0xb2964
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6a76: @0xb2970
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6a96: @0xb297c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa6ae0: @0xb2988
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa6d48: @0xb2994
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa6df4: @0xb29a0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa6ea4: @0xb29ac
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa6ff4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa6ffc: @0xb29b8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa702c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa703c: @0xb29c4
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa70dc: @0xb29d0
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa71f4: @0xb29dc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa725c: @0xb29e8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa7290: @0xb29f4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa72c4: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa72d0: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa72e2: 0x1 [cantunwind]

0xa7314: @0xb2a00
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa735c: @0xb2a0c
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa7390: @0xb2a18
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa73d8: @0xb2a24
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa7410: @0xb2a30
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa744c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa7452: @0xb2a3c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa7474: 0x80978408
  Compact model index: 0
  0x97      vsp = r7
  0x84 0x08 pop {r7, r14}

0xa7488: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa74c8: @0xb2a48
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa751c: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa7536: @0xb2a54
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa7568: @0xb2a60
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x80 pop {r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa75cc: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa75dc: @0xb2a6c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa7654: @0xb2a78
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa76c8: @0xb2a84
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa7774: @0xb2a90
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa7830: @0xb2a9c
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa787c: @0xb2aa8
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa7890: @0xb2ab4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish
  0xb0      finish

0xa78c4: @0xb2ac0
  Compact model index: 1
  0x97      vsp = r7
  0x45      vsp = vsp - 24
  0x80 0xb0 pop {r8, r9, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa7924: @0xb2acc
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa7968: @0xb2ad8
  Compact model index: 1
  0x97      vsp = r7
  0x46      vsp = vsp - 28
  0x80 0xf0 pop {r8, r9, r10, r11}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa7b10: @0xb2ae4
  Compact model index: 1
  0x97      vsp = r7
  0x41      vsp = vsp - 8
  0x84 0x0b pop {r4, r5, r7, r14}
  0xb0      finish
  0xb0      finish

0xa7b4c: @0xb2af0
  Compact model index: 1
  0x97      vsp = r7
  0x43      vsp = vsp - 16
  0x80 0x10 pop {r8}
  0xab      pop {r4, r5, r6, r7, r14}
  0xb0      finish

0xa7b94: 0x80b0b0b0
  Compact model index: 0
  0xb0      finish
  0xb0      finish
  0xb0      finish

0xa7fd8: 0x1 [cantunwind]

0xa8850: @0xb2afc
  Compact model index: 1
  0xb1 0x02 pop {r1}
  0x84 0x00 pop {r14}
  0xb0      finish
  0xb0      finish

0xa8860: 0x80b108a9
  Compact model index: 0
  0xb1 0x08 pop {r3}
  0xa9      pop {r4, r5, r14}

0xa88a4: 0x80840db0
  Compact model index: 0
  0x84 0x0d pop {r4, r6, r7, r14}
  0xb0      finish

0xa890c: 0x80b108ab
  Compact model index: 0
  0xb1 0x08 pop {r3}
  0xab      pop {r4, r5, r6, r7, r14}

0xa8984: 0x1 [cantunwind]

0xa8f74: 0x8002afb0
  Compact model index: 0
  0x02      vsp = vsp + 12
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}
  0xb0      finish

0xa90f0: 0x80b108af
  Compact model index: 0
  0xb1 0x08 pop {r3}
  0xaf      pop {r4, r5, r6, r7, r8, r9, r10, r11, r14}

0xa91fc: 0x1 [cantunwind]



Saved: /content/drive/MyDrive/LQ_ANALYSIS/OUTPUT/libextractor_mode_analysis.txt

