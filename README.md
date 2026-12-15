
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


===== extract_thumb | exit=0 =====

/content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so:     file format elf32-littlearm


Disassembly of section .text:

0003e240 <operator delete[](void*)+0x5ea4>:
   3e240:	e0f3      	b.n	3e42a <ExtractFile2+0x9e>
   3e242:	594d      	ldr	r5, [r1, r5]
   3e244:	a2b6      	add	r2, pc, #728	@ (adr r2, 3e520 <ExtractFile2+0x194>)
   3e246:	572f      	ldrsb	r7, [r5, r4]
   3e248:	b2b3      	uxth	r3, r6
   3e24a:	52f2      	strh	r2, [r6, r3]
   3e24c:	62ba      	str	r2, [r7, #40]	@ 0x28
   3e24e:	50f9      	str	r1, [r7, r3]
   3e250:	3a82      	subs	r2, #130	@ 0x82
   3e252:	5a0f      	ldrh	r7, [r1, r0]

0003e254 <ExtractInit>:
   3e254:	ff42 5b9f 	vqrdmlah.s<illegal width 8>	d21, d18, d15
   3e258:	02aa      	lsls	r2, r5, #10
   3e25a:	503f      	str	r7, [r7, r0]
   3e25c:	62ba      	str	r2, [r7, #40]	@ 0x28
   3e25e:	50ff      	str	r7, [r7, r3]
   3e260:	d2b2      	bcs.n	3e1c8 <operator delete[](void*)+0x5e2c>
   3e262:	5312      	strh	r2, [r2, r4]
   3e264:	b236      	sxth	r6, r6
   3e266:	572d      	ldrsb	r5, [r5, r4]
   3e268:	b2b2      	uxth	r2, r6
   3e26a:	552d      	strb	r5, [r5, r4]
   3e26c:	b2b2      	uxth	r2, r6
   3e26e:	51e2      	str	r2, [r4, r7]
   3e270:	b2aa      	uxth	r2, r5
   3e272:	a8b2      	add	r0, sp, #712	@ 0x2c8
   3e274:	b2aa      	uxth	r2, r5
   3e276:	5112      	str	r2, [r2, r4]
   3e278:	c2b1      	stmia	r2!, {r0, r4, r5, r7}
   3e27a:	5312      	strh	r2, [r2, r4]
   3e27c:	f2b0 5312 			@ <UNDEFINED> instruction: 0xf2b05312
   3e280:	e2b3      	b.n	3e7ea <JNI_OnLoad+0x4a>
   3e282:	5312      	strh	r2, [r2, r4]
   3e284:	32ba      	adds	r2, #186	@ 0xba
   3e286:	5729      	ldrsb	r1, [r5, r4]
   3e288:	e3ef      	b.n	3ea6a <JNI_OnLoad+0x2ca>
   3e28a:	594d      	ldr	r5, [r1, r5]
   3e28c:	a2d2      	add	r2, pc, #840	@ (adr r2, 3e5d8 <ExtractFile2+0x24c>)
   3e28e:	572d      	ldrsb	r5, [r5, r4]
   3e290:	b2e2      	uxtb	r2, r4
   3e292:	4072      	eors	r2, r6
   3e294:	92ee      	str	r2, [sp, #952]	@ 0x3b8
   3e296:	572d      	ldrsb	r5, [r5, r4]
   3e298:	82b6      	strh	r6, [r6, #20]
   3e29a:	5312      	strh	r2, [r2, r4]
   3e29c:	a2b3      	add	r2, pc, #716	@ (adr r2, 3e56c <ExtractFile2+0x1e0>)
   3e29e:	523d      	strh	r5, [r7, r0]
   3e2a0:	92b0      	str	r2, [sp, #704]	@ 0x2c0
   3e2a2:	552d      	strb	r5, [r5, r4]
   3e2a4:	b2b2      	uxth	r2, r6
   3e2a6:	5733      	ldrsb	r3, [r6, r4]
   3e2a8:	a2b4      	add	r2, pc, #720	@ (adr r2, 3e57c <ExtractFile2+0x1f0>)
   3e2aa:	5312      	strh	r2, [r2, r4]
   3e2ac:	92ba      	str	r2, [sp, #744]	@ 0x2e8
   3e2ae:	5030      	str	r0, [r6, r0]
   3e2b0:	92b2      	str	r2, [sp, #712]	@ 0x2c8
   3e2b2:	5732      	ldrsb	r2, [r6, r4]
   3e2b4:	92b2      	str	r2, [sp, #712]	@ 0x2c8
   3e2b6:	5112      	str	r2, [r2, r4]
   3e2b8:	b332      	cbz	r2, 3e308 <ExtractUnInit+0x4>
   3e2ba:	5a3f      	ldrh	r7, [r7, r0]
   3e2bc:	92a6      	str	r2, [sp, #664]	@ 0x298
   3e2be:	5732      	ldrsb	r2, [r6, r4]
   3e2c0:	92b6      	str	r2, [sp, #728]	@ 0x2d8
   3e2c2:	5032      	str	r2, [r6, r0]
   3e2c4:	b83d      			@ <UNDEFINED> instruction: 0xb83d
   3e2c6:	46f0      	mov	r8, lr
   3e2c8:	92b7      	str	r2, [sp, #732]	@ 0x2dc
   3e2ca:	5312      	strh	r2, [r2, r4]
   3e2cc:	bafc      	revsh	r4, r7
   3e2ce:	59b2      	ldr	r2, [r6, r6]
   3e2d0:	b296      	uxth	r6, r2
   3e2d2:	572d      	ldrsb	r5, [r5, r4]
   3e2d4:	b2b2      	uxth	r2, r6
   3e2d6:	552d      	strb	r5, [r5, r4]
   3e2d8:	a292      	add	r2, pc, #584	@ (adr r2, 3e524 <ExtractFile2+0x198>)
   3e2da:	572d      	ldrsb	r5, [r5, r4]
   3e2dc:	b2b3      	uxth	r3, r6
   3e2de:	5032      	str	r2, [r6, r0]
   3e2e0:	a2b3      	add	r2, pc, #716	@ (adr r2, 3e5b0 <ExtractFile2+0x224>)
   3e2e2:	523d      	strh	r5, [r7, r0]
   3e2e4:	b2b2      	uxth	r2, r6
   3e2e6:	5733      	ldrsb	r3, [r6, r4]
   3e2e8:	62aa      	str	r2, [r5, #40]	@ 0x28
   3e2ea:	50f9      	str	r1, [r7, r3]
   3e2ec:	3f42      	subs	r7, #66	@ 0x42
   3e2ee:	5a0f      	ldrh	r7, [r1, r0]
   3e2f0:	13be      	asrs	r6, r7, #14
   3e2f2:	b2ba      	uxth	r2, r7
   3e2f4:	126e      	asrs	r6, r5, #9
   3e2f6:	b2ba      	uxth	r2, r7
   3e2f8:	24ca      	movs	r4, #202	@ 0xca
   3e2fa:	b2ba      	uxth	r2, r7
   3e2fc:	1212      	asrs	r2, r2, #8
   3e2fe:	b2ba      	uxth	r2, r7
   3e300:	1226      	asrs	r6, r4, #8
   3e302:	b2ba      	uxth	r2, r7

0003e304 <ExtractUnInit>:
   3e304:	fea2 5b9f 	mcr2	11, 5, r5, cr2, cr15, {4}	@ <UNPREDICTABLE>
   3e308:	02ba      	lsls	r2, r7, #10
   3e30a:	503f      	str	r7, [r7, r0]
   3e30c:	f2e6 572d 			@ <UNDEFINED> instruction: 0xf2e6572d
   3e310:	b2e6      	uxtb	r6, r4
   3e312:	572d      	ldrsb	r5, [r5, r4]
   3e314:	f2b6 523d 			@ <UNDEFINED> instruction: 0xf2b6523d
   3e318:	b2b2      	uxth	r2, r6
   3e31a:	552d      	strb	r5, [r5, r4]
   3e31c:	b2b3      	uxth	r3, r6
   3e31e:	50e2      	str	r2, [r4, r3]
   3e320:	b2b2      	uxth	r2, r6
   3e322:	5736      	ldrsb	r6, [r6, r4]
   3e324:	3ea2      	subs	r6, #162	@ 0xa2
   3e326:	7a0f      	ldrb	r7, [r1, #8]
   3e328:	b2f2      	uxtb	r2, r6
   3e32a:	572d      	ldrsb	r5, [r5, r4]
   3e32c:	b2b2      	uxth	r2, r6
   3e32e:	552d      	strb	r5, [r5, r4]
   3e330:	ba8e      	hlt	0x000e
   3e332:	59b2      	ldr	r2, [r6, r6]
   3e334:	b28a      	uxth	r2, r1
   3e336:	572d      	ldrsb	r5, [r5, r4]
   3e338:	b2b2      	uxth	r2, r6
   3e33a:	552d      	strb	r5, [r5, r4]
   3e33c:	b2b2      	uxth	r2, r6
   3e33e:	51e2      	str	r2, [r4, r7]
   3e340:	b2b0      	uxth	r0, r6
   3e342:	b8b2      			@ <UNDEFINED> instruction: 0xb8b2
   3e344:	a2b2      	add	r2, pc, #712	@ (adr r2, 3e610 <ExtractFile2+0x284>)
   3e346:	5722      	ldrsb	r2, [r4, r4]
   3e348:	a2aa      	add	r2, pc, #680	@ (adr r2, 3e5f4 <ExtractFile2+0x268>)
   3e34a:	5723      	ldrsb	r3, [r4, r4]
   3e34c:	4d83      	ldr	r5, [pc, #524]	@ (3e55c <ExtractFile2+0x1d0>)
   3e34e:	539d      	strh	r5, [r3, r6]
   3e350:	b292      	uxth	r2, r2
   3e352:	572d      	ldrsb	r5, [r5, r4]
   3e354:	a2b2      	add	r2, pc, #712	@ (adr r2, 3e620 <ExtractFile2+0x294>)
   3e356:	5112      	str	r2, [r2, r4]
   3e358:	a2b2      	add	r2, pc, #712	@ (adr r2, 3e624 <ExtractFile2+0x298>)
   3e35a:	5736      	ldrsb	r6, [r6, r4]
   3e35c:	b2b2      	uxth	r2, r6
   3e35e:	523d      	strh	r5, [r7, r0]
   3e360:	a2b2      	add	r2, pc, #712	@ (adr r2, 3e62c <ExtractFile2+0x2a0>)
   3e362:	5732      	ldrsb	r2, [r6, r4]
   3e364:	3ea2      	subs	r6, #162	@ 0xa2
   3e366:	5a0f      	ldrh	r7, [r1, r0]
   3e368:	12d2      	asrs	r2, r2, #11
   3e36a:	b2ba      	uxth	r2, r7
   3e36c:	12ee      	asrs	r6, r5, #11
   3e36e:	b2ba      	uxth	r2, r7
   3e370:	12fe      	asrs	r6, r7, #11
   3e372:	b2ba      	uxth	r2, r7
   3e374:	12f2      	asrs	r2, r6, #11
   3e376:	b2ba      	uxth	r2, r7
   3e378:	12ae      	asrs	r6, r5, #10
   3e37a:	b2ba      	uxth	r2, r7

0003e37c <ExtractFile>:
   3e37c:	92b6      	str	r2, [sp, #728]	@ 0x2d8
   3e37e:	572d      	ldrsb	r5, [r5, r4]
   3e380:	92b0      	str	r2, [sp, #704]	@ 0x2c0
   3e382:	552d      	strb	r5, [r5, r4]
   3e384:	b10d      	cbz	r5, 3e38a <ExtractFile+0xe>
   3e386:	58b2      	ldr	r2, [r6, r2]
   3e388:	2d4a      	cmp	r5, #74	@ 0x4a
   3e38a:	b2ba      	uxth	r2, r7

0003e38c <ExtractFile2>:
   3e38c:	82b6      	strh	r6, [r6, #20]
   3e38e:	572d      	ldrsb	r5, [r5, r4]
   3e390:	82b1      	strh	r1, [r6, #20]
   3e392:	552d      	strb	r5, [r5, r4]
   3e394:	b0e0      	sub	sp, #384	@ 0x180
   3e396:	58b2      	ldr	r2, [r6, r2]
   3e398:	2d5a      	cmp	r5, #90	@ 0x5a
   3e39a:	b2ba      	uxth	r2, r7
   3e39c:	b2b6      	uxth	r6, r6
   3e39e:	572d      	ldrsb	r5, [r5, r4]
/usr/bin/arm-linux-gnueabihf-objdump: /content/drive/MyDrive/LQ_ANALYSIS/WORK/EXTRACTED/02_config.armeabi_v7a/lib/armeabi-v7a/libextractor.so: version count (831) does not match symbol count (846)


===== oodle_arm | exit=0 =====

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


===== kraken_arm | exit=0 =====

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


===== mapping_symbols | exit=0 =====
No mapping symbols found in symbol tables.

===== RAW ExtractInit =====
0003e254: 42 ff 9f 5b aa 02 3f 50 ba 62 ff 50 b2 d2 12 53
0003e264: 36 b2 2d 57 b2 b2 2d 55 b2 b2 e2 51 aa b2 b2 a8
0003e274: aa b2 12 51 b1 c2 12 53 b0 f2 12 53 b3 e2 12 53
0003e284: ba 32 29 57 ef e3 4d 59 d2 a2 2d 57 e2 b2 72 40
0003e294: ee 92 2d 57 b6 82 12 53 b3 a2 3d 52 b0 92 2d 55
0003e2a4: b2 b2 33 57 b4 a2 12 53 ba 92 30 50 b2 92 32 57
0003e2b4: b2 92 12 51 32 b3 3f 5a a6 92 32 57 b6 92 32 50
0003e2c4: 3d b8 f0 46 b7 92 12 53 fc ba b2 59 96 b2 2d 57
0003e2d4: b2 b2 2d 55 92 a2 2d 57 b3 b2 32 50 b3 a2 3d 52
0003e2e4: b2 b2 33 57 aa 62 f9 50 42 3f 0f 5a be 13 ba b2
0003e2f4: 6e 12 ba b2 ca 24 ba b2 12 12 ba b2 26 12 ba b2
0003e304: a2 fe 9f 5b ba 02 3f 50 e6 f2 2d 57 e6 b2 2d 57
0003e314: b6 f2 3d 52 b2 b2 2d 55 b3 b2 e2 50 b2 b2 36 57
0003e324: a2 3e 0f 7a f2 b2 2d 57 b2 b2 2d 55 8e ba b2 59
0003e334: 8a b2 2d 57 b2 b2 2d 55 b2 b2 e2 51 b0 b2 b2 b8
0003e344: b2 a2 22 57 aa a2 23 57 83 4d 9d 53 92 b2 2d 57
0003e354: b2 a2 12 51 b2 a2 36 57 b2 b2 3d 52 b2 a2 32 57
0003e364: a2 3e 0f 5a d2 12 ba b2 ee 12 ba b2 fe 12 ba b2
0003e374: f2 12 ba b2 ae 12 ba b2 b6 92 2d 57 b0 92 2d 55
0003e384: 0d b1 b2 58 4a 2d ba b2 b6 82 2d 57 b1 82 2d 55
0003e394: e0 b0 b2 58 5a 2d ba b2 b6 b2 2d 57

===== RAW OodleLZ_Decompress =====
00041af0: 42 07 b1 1d 9f 5b b2 bd 23 02 be f4 6d 4a 86 a4
00041b00: 33 f4 6d 4a 9e b4 cb f6 28 f4 ca f6 21 f4 bb da
00041b10: b2 da b2 da bb da f5 4a 96 be db 01 6d 4a aa b4
00041b20: b2 90 b2 91 ca f6 3a f5 b7 f4 09 43 b2 bd 9a 62
00041b30: 0b 43 b2 bd b2 42 6e 30 08 43 b2 bd 81 62 c8 db
00041b40: b2 98 f4 62 fd 44 4d c2 19 59 b0 b3 72 40 b1 b2
00041b50: b3 f0 f6 62 63 45 96 5a 6d 4a 52 b7 ca f6 b2 da
00041b60: b4 da 24 01 6d 4a 6a a7 b2 92 6d 4a 6a 87 f2 40
00041b70: 76 e0 cb f6 c9 f6 95 52 fd 42 4d 87 09 43 b2 bd
00041b80: 64 63 63 45 bc 5a 6d 4a fe b4 ca f6 b2 da b4 da
00041b90: 6c 03 6d 4a f6 a4 b2 92 6d 4a f2 84 f2 40 14 e0
00041ba0: cb f6 c9 f6 a2 52 62 45 4e 5d 6d 4a a2 b4 ca f6
00041bb0: b2 da b4 da fc 03 6d 4a ba a4 b2 92 6d 4a b6 84
00041bc0: f2 40 19 e0 cb f6 c9 f6 02 f5 62 45 42 5d b2 96
00041bd0: 08 52 b2 94 f5 4a f2 ee f5 4a fa 0e b6 52 f5 4a
00041be0: fa 9e bc f4 f5 4a f2 ee fa f4 93 f4 e0 f4 0f db
00041bf0: f5 4a 8e fe 63 45 9c 5a b4 59 b8 b6 32 f4 ba 43

===== RAW OodleKraken =====
0004424c: 42 07 b1 1d 9f 5b b2 bd 35 02 bc f4 b6 f4 04 47
0004425c: b2 8d 82 f4 1a 0d fd 46 b2 82 b3 9c 0a 0d fd 46
0004426c: b2 82 2a f4 b2 59 f2 b2 ff 40 92 b3 23 f4 f7 aa
0004427c: 7c 45 2e 5e 0a db 72 03 4b db 3f f0 a7 6f 7c 45
0004428c: 38 5e 85 fa ca f6 b2 da b4 da 8c 03 87 fb b2 92
0004429c: 87 f9 f2 44 cb d0 cb f6 c9 f6 02 f5 7c 45 32 5e
000442ac: b2 92 b5 02 0f 5a b2 bd 42 0f 65 5b b6 93 b2 9a
000442bc: 65 5b b0 01 bd 62 7f 5b b2 01 f1 f4 7f 5b b0 93
000442cc: 83 f4 7f 5b b6 b7 92 f4 f8 f4 7c 45 aa 5f b5 02
000442dc: 0f 5a b2 bd 42 0f af fa ba 93 ca f6 b2 da b0 da
000442ec: 9a f4 22 f5 30 f4 08 43 b2 bd a9 62 4a da 83 f4
000442fc: b3 22 f8 f4 8a db f1 f4 b0 22 ca db 7f 4a b2 02
0004430c: 7f 5b b1 b8 92 f4 b7 27 7c 45 4a 5e b6 f4 a2 fa
0004431c: ca f6 b2 da b3 da e2 f4 3a f5 92 f4 b5 02 0f 5a
0004432c: b2 bd 42 0f 9a f4 7c 45 fa 5e 7c 45 86 5e bb fa
0004433c: ca f6 b2 da b4 da b2 9c 02 62 b5 fb b2 92 b5 f9
0004434c: f2 44 30 d0 cb f6 c9 f6 15 55 b2 0d fc 84 ba b2
0004435c: ae 84 ba b2 46 87 ba b2 a8 5d b4 b2 7a b3 b5 b2
0004436c: 12 84 ba b2 7a 5d b4 b2 90 b0 b5 b2 02 07 b0 1d
0004437c: 30 02 b7 f4

Saved: /content/drive/MyDrive/LQ_ANALYSIS/OUTPUT/libextractor_dual_mode.txt

