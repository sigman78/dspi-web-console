# Changelog

All notable changes to dspi-web-console are documented here. Entries are
generated automatically by [release-please](https://github.com/googleapis/release-please)
from [Conventional Commit](https://www.conventionalcommits.org/) messages, and
this project follows [Semantic Versioning](https://semver.org/) (currently in the
`0.x` pre-1.0 line — minor versions may include breaking changes).

## [1.2.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v1.1.1...dspi-console-web-v1.2.0) (2026-12-03)


### Features

* **device:** connect firmware 1.1.7 paged devices read-only ([#167](https://github.com/sigman78/dspi-web-console/issues/167)) ([84f374c](https://github.com/sigman78/dspi-web-console/commit/84f374c82c5699b305ca08eff745ad3b2df759bb))
* **device:** port reshaped commands and make paged devices writable ([#169](https://github.com/sigman78/dspi-web-console/issues/169)) ([58278eb](https://github.com/sigman78/dspi-web-console/commit/58278ebbe87299a4d6c252381aabfc7e6bc10de0))
* **inputs:** input blocks for firmware 1.1.7 ([#170](https://github.com/sigman78/dspi-web-console/issues/170)) ([0ae9b8d](https://github.com/sigman78/dspi-web-console/commit/0ae9b8d7624221e8d6e9e9a0f6944991f1015937))
* **landing:** product landing page with studio background video ([#177](https://github.com/sigman78/dspi-web-console/issues/177)) ([582547f](https://github.com/sigman78/dspi-web-console/commit/582547ffffcb9b80c18147b0e69f48aaf2566966))
* **protocol:** paged request executor and mock paged firmware ([#166](https://github.com/sigman78/dspi-web-console/issues/166)) ([33266d2](https://github.com/sigman78/dspi-web-console/commit/33266d26952c2ff67c5e985d9ca8d80951600adb))
* **protocol:** translate 1.1.6 requests onto paged commands ([#168](https://github.com/sigman78/dspi-web-console/issues/168)) ([d74a451](https://github.com/sigman78/dspi-web-console/commit/d74a45104903c57498e5e3a0bfcafa3045a806cf))
* **protocol:** vendor the paged command registry ([#163](https://github.com/sigman78/dspi-web-console/issues/163)) ([1111188](https://github.com/sigman78/dspi-web-console/commit/111118826fcb8e52d8eccd852bcd109cee8b60a8))


### Bug Fixes

* **transport:** refuse commands the connected protocol generation does not speak ([#162](https://github.com/sigman78/dspi-web-console/issues/162)) ([756feac](https://github.com/sigman78/dspi-web-console/commit/756feacc48cda48fed2a32af0a39bece806c2aa5))

## [1.1.1](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v1.1.0...dspi-console-web-v1.1.1) (2026-11-22)


### Bug Fixes

* **about:** list the 1.1 changes under LATEST CHANGES ([#173](https://github.com/sigman78/dspi-web-console/issues/173)) ([5019142](https://github.com/sigman78/dspi-web-console/commit/5019142f0142e9851b1704400dc77b3388f30c0a))
* **setup:** rename the device from an edit button in the DEVICE panel ([#174](https://github.com/sigman78/dspi-web-console/issues/174)) ([f536e63](https://github.com/sigman78/dspi-web-console/commit/f536e633c800603663cdb230991a31e26acb3400))

## [1.1.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v1.0.1...dspi-console-web-v1.1.0) (2026-11-22)


### Features

* **fw:** 1.1.6 release parity - device and input source names, CS caps v22, RTA config notify ([#160](https://github.com/sigman78/dspi-web-console/issues/160)) ([ca21316](https://github.com/sigman78/dspi-web-console/commit/ca2131668bca39b3534820efd8b25c0f3c67c225))
* **names:** rename the device and input sources ([#161](https://github.com/sigman78/dspi-web-console/issues/161)) ([5bae9c2](https://github.com/sigman78/dspi-web-console/commit/5bae9c2f9e396d97ecaaf7aefc022f39b7b607fa))
* **room:** flare the scene on musical hits ([#158](https://github.com/sigman78/dspi-web-console/issues/158)) ([e04e202](https://github.com/sigman78/dspi-web-console/commit/e04e202d4e8c27e44d946530c6590ecf4e2f47ba))
* **room:** pin the scene hue to a preset ([#157](https://github.com/sigman78/dspi-web-console/issues/157)) ([359c81a](https://github.com/sigman78/dspi-web-console/commit/359c81a3d2ec04e33df3fa3a198371c419814edc))


### Bug Fixes

* **connect:** probe the paged protocol before any other request ([#159](https://github.com/sigman78/dspi-web-console/issues/159)) ([dca5725](https://github.com/sigman78/dspi-web-console/commit/dca57258c16dcac918551ee081d38d24ef395fe1))
* **eq:** keep a bypassed band bypassed when it is edited ([#171](https://github.com/sigman78/dspi-web-console/issues/171)) ([f71df49](https://github.com/sigman78/dspi-web-console/commit/f71df4982c9cb1bae9f068de0d295375c526cd5b))
* **meters:** clear clips with the IN request the firmware handles ([#165](https://github.com/sigman78/dspi-web-console/issues/165)) ([eec31d6](https://github.com/sigman78/dspi-web-console/commit/eec31d6151f1fca178b9d4074840db9c3190eefd))

## [1.0.1](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v1.0.0...dspi-console-web-v1.0.1) (2026-11-02)


### Bug Fixes

* **ui:** clearer routing chips, channel marks and control-surface lists ([#155](https://github.com/sigman78/dspi-web-console/issues/155)) ([5929010](https://github.com/sigman78/dspi-web-console/commit/5929010e84d4b81aa2164373ccdd85a1717c512e))

## [1.0.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.12.0...dspi-console-web-v1.0.0) (2026-10-29)


### Features

* **about:** project column with licence, links and DSPi references ([#151](https://github.com/sigman78/dspi-web-console/issues/151)) ([6139869](https://github.com/sigman78/dspi-web-console/commit/6139869ff5213162354c1c9acba90a35ff4e74ac))
* **fw:** catch up with the 1.1.6 release branch past beta5 ([#146](https://github.com/sigman78/dspi-web-console/issues/146)) ([93383c0](https://github.com/sigman78/dspi-web-console/commit/93383c0d291c510cf3efc3b4056ce05754b6b255))
* **fw:** drop pre-1.1.5 firmware support, floor moves to wire V28 ([#145](https://github.com/sigman78/dspi-web-console/issues/145)) ([47f39e6](https://github.com/sigman78/dspi-web-console/commit/47f39e63f2d5537faf3db4a79d99c1751554dc67))
* **room:** VU meters for inputs and outputs, scene hue slider ([#150](https://github.com/sigman78/dspi-web-console/issues/150)) ([2fe324b](https://github.com/sigman78/dspi-web-console/commit/2fe324babad8ee99205eae8ec3c26ab79fb8b3e4))
* **ui:** room visualizer with onboard RTA spectrum ([#147](https://github.com/sigman78/dspi-web-console/issues/147)) ([9746dba](https://github.com/sigman78/dspi-web-console/commit/9746dbaeda05d8bd40cec267217656625c63c814))
* **ui:** UI refresh ([#144](https://github.com/sigman78/dspi-web-console/issues/144)) ([43c05bd](https://github.com/sigman78/dspi-web-console/commit/43c05bd024cfa68eba4a5f946ebb84d7a8c9956c))


### Miscellaneous Chores

* release 1.0.0 ([d68f7ac](https://github.com/sigman78/dspi-web-console/commit/d68f7ac4c93fc411e20459ee4c79cbfe4834c4c7))

## [0.12.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.11.0...dspi-console-web-v0.12.0) (2026-10-13)


### Features

* **eq:** link channel pairs so EQ edits mirror across members ([#141](https://github.com/sigman78/dspi-web-console/issues/141)) ([6fdba42](https://github.com/sigman78/dspi-web-console/commit/6fdba4239ce872632a41feb29c934ea2d4e0b7b4))
* **processing:** per-output limiter - REQ_LIMITER 0x81, link groups, GR meter, PR.07 LIMITER panel (fw 1.1.6-beta4) ([#140](https://github.com/sigman78/dspi-web-console/issues/140)) ([a072356](https://github.com/sigman78/dspi-web-console/commit/a072356ff5aa72f1339aae2762a9a4e4f5aa9cc7))
* **wire:** wire V32 tube preamp and output limiter sections (fw 1.1.6-beta4) ([#139](https://github.com/sigman78/dspi-web-console/issues/139)) ([86197ef](https://github.com/sigman78/dspi-web-console/commit/86197ef87998be45869b4c37b2e66814d250c391))

## [0.11.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.10.0...dspi-console-web-v0.11.0) (2026-09-20)


### Features

* **cs:** caps v5-v7, v9+ caps, length-aware CS status packet, caps-shaped mock catalog ([#118](https://github.com/sigman78/dspi-web-console/issues/118)) ([0176005](https://github.com/sigman78/dspi-web-console/commit/0176005f1059a3857dfcfc8d5bf025269d60aea3))
* **cs:** I2C displays - CsDisplayCfg/Page/Status codecs, opcodes 0x27-0x2B, CT.05 DISPLAY editor ([#123](https://github.com/sigman78/dspi-web-console/issues/123)) ([2bb3b2e](https://github.com/sigman78/dspi-web-console/commit/2bb3b2e0e65a353ff75ea4326fda4b09a4d875f9))
* **cs:** indicator on/off delays and brightness ceiling ([#119](https://github.com/sigman78/dspi-web-console/issues/119)) ([daa14e4](https://github.com/sigman78/dspi-web-console/commit/daa14e4bbe4e3aa9a3a67344f1b7f4408cf25f2c))
* **cs:** macros - CsMacro codecs, opcodes 0x22-0x25, MACROS editor ([#122](https://github.com/sigman78/dspi-web-console/issues/122)) ([e3d83c9](https://github.com/sigman78/dspi-web-console/commit/e3d83c93d212e9cd43dfd6e1522da3607297cedb))
* **cs:** target groups - CsGroup codec, opcodes 0x20/0x21/0x26, CT.03 GROUPS editor ([#121](https://github.com/sigman78/dspi-web-console/issues/121)) ([c8c483e](https://github.com/sigman78/dspi-web-console/commit/c8c483ea54004413cd4e1f856b8955d955cba23f))
* **processing:** subharm band levels to +12 dB on wire V30 (fw 1.1.6-beta3) ([#134](https://github.com/sigman78/dspi-web-console/issues/134)) ([81eea57](https://github.com/sigman78/dspi-web-console/commit/81eea574799cef3328a0d60c0deb8e7c1a5bf7ff))
* **processing:** subharm V30 controls - third band, selectivity, ceiling, pair link, solo, sub meter (fw 1.1.6-beta3) ([#133](https://github.com/sigman78/dspi-web-console/issues/133)) ([d41d6d6](https://github.com/sigman78/dspi-web-console/commit/d41d6d69d735263fd537fa9d557d2d760e1e5bac))
* **protocol:** length-aware 6-byte GET_PLATFORM read (fw 1.1.6) ([#124](https://github.com/sigman78/dspi-web-console/issues/124)) ([712f6bb](https://github.com/sigman78/dspi-web-console/commit/712f6bb80b2c009c7904a1355a4d56cf6d38f960))
* **system:** firmware git build stamp line in the DEVICE panel via GET_BUILD_INFO 0x80 (fw 1.1.6) ([#126](https://github.com/sigman78/dspi-web-console/issues/126)) ([0d8ae24](https://github.com/sigman78/dspi-web-console/commit/0d8ae24a50f56554a255613c7644042bf127a430))
* **system:** report the firmware pre-release ordinal and drop the stale BAR warning (fw 1.1.6-beta3) ([#135](https://github.com/sigman78/dspi-web-console/issues/135)) ([ddc1925](https://github.com/sigman78/dspi-web-console/commit/ddc1925ab50298d93ed18099ec3d974fd4d2a356))
* **ui:** subharmonic synthesizer panel (PR.06) with live headroom readout and RESERVE (fw 1.1.6) ([#125](https://github.com/sigman78/dspi-web-console/issues/125)) ([01df6e6](https://github.com/sigman78/dspi-web-console/commit/01df6e6ce7acb95322df5aca27669bd47a6443a4))
* **wire:** V27/V28 support - upmix centre OFF, fourth S/PDIF input, first-order LP/HP ([#117](https://github.com/sigman78/dspi-web-console/issues/117)) ([2c98c24](https://github.com/sigman78/dspi-web-console/commit/2c98c248f7be686aa002ca10b499be5c0336d343))
* **wire:** V29 support - subharmonic synthesizer section, opcodes 0x10-0x1A, caps v14 nouns ([#120](https://github.com/sigman78/dspi-web-console/issues/120)) ([4c9d55b](https://github.com/sigman78/dspi-web-console/commit/4c9d55bdd3fb9bce92eb26afdc9372183cf54034))
* **wire:** wire V30 subharm section tail (fw 1.1.6-beta3) ([#132](https://github.com/sigman78/dspi-web-console/issues/132)) ([aaa3623](https://github.com/sigman78/dspi-web-console/commit/aaa36230f83b2f9eb29d8026f726c97c855fc79b))

## [0.10.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.9.0...dspi-console-web-v0.10.0) (2026-09-02)


### Features

* **diag:** field-level paramChanged decode and capture buffer in wire monitor ([#114](https://github.com/sigman78/dspi-web-console/issues/114)) ([e664647](https://github.com/sigman78/dspi-web-console/commit/e664647770bd438c32ac30b155636cb9a1c33aee))
* **ui:** pin map, popover pin pickers, and debug-gated SYSTEM tab layout ([#115](https://github.com/sigman78/dspi-web-console/issues/115)) ([7f032f8](https://github.com/sigman78/dspi-web-console/commit/7f032f8bd9b590c5f21bded6612cf1ba4175db71))

## [0.9.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.8.0...dspi-console-web-v0.9.0) (2026-08-20)


### Features

* **cs:** Control Surfaces caps v4 nouns (35-48) and the ms unit ([#104](https://github.com/sigman78/dspi-web-console/issues/104)) ([cbb24f0](https://github.com/sigman78/dspi-web-console/commit/cbb24f0f6a976d8dceeba9b02155fd735143a102))
* **protocol:** decode SpdifBufferStats fill_centi_pct ([#96](https://github.com/sigman78/dspi-web-console/issues/96)) ([252695d](https://github.com/sigman78/dspi-web-console/commit/252695dcc880bd95bbf053732965b7084f14e5b1))
* **protocol:** sys clock wire layer (REQ_SET/GET_SYS_CLOCK 0x40/0x41) ([#99](https://github.com/sigman78/dspi-web-console/issues/99)) ([d0162cf](https://github.com/sigman78/dspi-web-console/commit/d0162cfadf0393ef3141118258bd647eb387fe42))
* **ui:** ADAT input support (0x68-0x6E) with SY.15 panel, source entry, rate authority ([#103](https://github.com/sigman78/dspi-web-console/issues/103)) ([be369b4](https://github.com/sigman78/dspi-web-console/commit/be369b464218140ab0330ac52073f944caefc84a))
* **ui:** ADAT output panel (SY.14) with pin reservation and live status ([#101](https://github.com/sigman78/dspi-web-console/issues/101)) ([ac2cd69](https://github.com/sigman78/dspi-web-console/commit/ac2cd6973df9114e783ada523975c303046a5073))
* **ui:** dual-axis header volume slider (user/master) with click-to-cycle toggle ([#110](https://github.com/sigman78/dspi-web-console/issues/110)) ([e8fc906](https://github.com/sigman78/dspi-web-console/commit/e8fc9065ad8a3944bb296fc72ef4835b26532a4b))
* **ui:** fine-grained SPDIF fill in buffer stats (fill_centi_pct) ([#102](https://github.com/sigman78/dspi-web-console/issues/102)) ([430cb8d](https://github.com/sigman78/dspi-web-console/commit/430cb8dcee8cf8c75df053e5f2146a74d4b2ce14))
* **ui:** system clock panel (SY.13) with crash-fallback UX ([#100](https://github.com/sigman78/dspi-web-console/issues/100)) ([3dd4ec9](https://github.com/sigman78/dspi-web-console/commit/3dd4ec9cdffbb47cf5c5fa00bf13bb829aadff1e))


### Bug Fixes

* **cs:** fw 1.1.6 readiness — survive caps v13 surfaces, declare the support window ([#105](https://github.com/sigman78/dspi-web-console/issues/105)) ([b635ee7](https://github.com/sigman78/dspi-web-console/commit/b635ee778f540534429047d861140366e5b69092))

## [0.8.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.7.0...dspi-console-web-v0.8.0) (2026-07-25)


### Features

* **app:** adopt all granted devices at boot, add-device and reconnect plumbing (M2) ([#92](https://github.com/sigman78/dspi-web-console/issues/92)) ([8a248c7](https://github.com/sigman78/dspi-web-console/commit/8a248c769942c08f322d7dfd64fbaec58ceffb61))
* **app:** device switcher chips, add-device button, adopt-failure badges (M3) ([#93](https://github.com/sigman78/dspi-web-console/issues/93)) ([dba9d79](https://github.com/sigman78/dspi-web-console/commit/dba9d79616f5e0a5dae9c3bd4e67997690067de8))

## [0.7.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.6.0...dspi-console-web-v0.7.0) (2026-07-22)


### Features

* **dsp:** stereo upmixer support (device layer + panel) ([#87](https://github.com/sigman78/dspi-web-console/issues/87)) ([16d1cc9](https://github.com/sigman78/dspi-web-console/commit/16d1cc9e4a23f5ea0273f0e380592bffac13e7ec))
* **pins:** reset-to-default option in pin pickers (fw 0xFF escape hatch) ([#88](https://github.com/sigman78/dspi-web-console/issues/88)) ([ba06c0b](https://github.com/sigman78/dspi-web-console/commit/ba06c0bc5074578b1b77db2ec36b8986ddc9e400))
* **processing:** psychoacoustic bass panel (PR.04) ([#86](https://github.com/sigman78/dspi-web-console/issues/86)) ([797d0a9](https://github.com/sigman78/dspi-web-console/commit/797d0a9c26354343594690bdb3d81af51a752afc))
* **protocol:** fw wire V25-V26 support (stereo upmixer section) ([#84](https://github.com/sigman78/dspi-web-console/issues/84)) ([05e82e3](https://github.com/sigman78/dspi-web-console/commit/05e82e37588d873f74bbb4b6487d721b21343b24))


### Bug Fixes

* **protocol:** carry seq on ignored v2 notify frames; decode siggen/ADAT state events ([#85](https://github.com/sigman78/dspi-web-console/issues/85)) ([e5cc46b](https://github.com/sigman78/dspi-web-console/commit/e5cc46b4585ce79f73092cd031b9c1a84d24a401))

## [0.6.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.5.0...dspi-console-web-v0.6.0) (2026-07-13)


### Features

* **control-surfaces:** CS v2/v3 migration and IR remote command editor ([#76](https://github.com/sigman78/dspi-web-console/issues/76)) ([3ebde20](https://github.com/sigman78/dspi-web-console/commit/3ebde206b38684450067c6d13b04346e233dc570))
* **eq:** fw wire V22-V24 support and Linkwitz Transform filter ([#79](https://github.com/sigman78/dspi-web-console/issues/79)) ([a78c863](https://github.com/sigman78/dspi-web-console/commit/a78c8632ad11fa13e2405bd4752a673c97eb16c0))
* **processing:** per-output loudness and per-pair crossfeed masks (fw V19/V20) ([#77](https://github.com/sigman78/dspi-web-console/issues/77)) ([568e65e](https://github.com/sigman78/dspi-web-console/commit/568e65eef10dc115f952cbcbb87a262ef6a22681))
* **system:** I2S slave clock mode support (fw wire V21) ([#78](https://github.com/sigman78/dspi-web-console/issues/78)) ([6630cab](https://github.com/sigman78/dspi-web-console/commit/6630cab237a5746ac357e65c4fa223fcae4ca091))
* **ui:** move rail VU meters below the channel button face ([#80](https://github.com/sigman78/dspi-web-console/issues/80)) ([433108a](https://github.com/sigman78/dspi-web-console/commit/433108a1a1c1c71e8567c240170f0133fbd68c1b))

## [0.5.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.4.0...dspi-console-web-v0.5.0) (2026-07-10)


### Features

* multiple selectable S/PDIF inputs (fw 1.1.5) ([#68](https://github.com/sigman78/dspi-web-console/issues/68)) ([46d8af1](https://github.com/sigman78/dspi-web-console/commit/46d8af1af71ab46190adf66e2a194a75e8ca4887))
* **ui:** permanent mobile splash pointing phones to a PC ([#71](https://github.com/sigman78/dspi-web-console/issues/71)) ([d95c114](https://github.com/sigman78/dspi-web-console/commit/d95c1149d3cc137f30f914bc6618985a16e089a6))
* **ui:** segmented LED channel VU meters with per-channel row styling ([#70](https://github.com/sigman78/dspi-web-console/issues/70)) ([a4d7109](https://github.com/sigman78/dspi-web-console/commit/a4d710949bb0ad50873f4d8b1edef91002dcfcad))

## [0.4.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.3.0...dspi-console-web-v0.4.0) (2026-07-09)


### Features

* **leveller:** channel-aware volume leveller with per-input detector/apply masks ([#66](https://github.com/sigman78/dspi-web-console/issues/66)) ([34fba15](https://github.com/sigman78/dspi-web-console/commit/34fba158888c2b7a37225cbb2ea480b9c4a0176d))

## [0.3.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.2.0...dspi-console-web-v0.3.0) (2026-07-08)


### Features

* **bode:** crossover + first-order curves in the response plot ([2f156c6](https://github.com/sigman78/dspi-web-console/commit/2f156c6608abb44981052e9cdb8add230dcb5b2f))
* **eq:** AutoEQ profile library with user-saved entries ([5f60261](https://github.com/sigman78/dspi-web-console/commit/5f6026164bd733c483cecd5577427a4f50367bd6))
* **hero:** collapsed Linux USB setup guide on the connect screen ([f90c5a0](https://github.com/sigman78/dspi-web-console/commit/f90c5a04e3ae7e994b280c0470b268decbd04104))
* **linux:** one-line USB access setup script ([a2faae4](https://github.com/sigman78/dspi-web-console/commit/a2faae4b15fc579f31731b0b341a13d3564e20ce))
* **mixer:** follow the live active input count ([d1be6b3](https://github.com/sigman78/dspi-web-console/commit/d1be6b3a84abe27fa10747e2abb6899c5913477e))
* **notify:** name the UART/I2C param sources ([140b6dc](https://github.com/sigman78/dspi-web-console/commit/140b6dc3bc4077c7ce0cddb2b8b9f38d7fe49cfe))
* **pins:** dynamic control-interface pin ownership ([0c65db7](https://github.com/sigman78/dspi-web-console/commit/0c65db7748a78afcd6e9696b97e1b34234a0d1e2))
* **proto:** chunked bulk-params access for the WinUSB 4 KB cap ([486611f](https://github.com/sigman78/dspi-web-console/commit/486611f86bb5c979fdc846aeb070a17bfb2723e1))
* **proto:** dual-wire foundation for fw 1.1.5 (wire V16) ([3beeea0](https://github.com/sigman78/dspi-web-console/commit/3beeea086f7e288815df35f4634c63d179a94125))
* **proto:** external control-interface config surface ([84b664f](https://github.com/sigman78/dspi-web-console/commit/84b664ff11ccc28f77eef6089a924bac989ad4fe))
* **runtime:** V16 runtime wiring (input-format notify, meters remap, I2S + crossover actions) ([d84c31d](https://github.com/sigman78/dspi-web-console/commit/d84c31d3ff96b07a9c2a6920b353d7a77a2c92af))
* **transport:** serialize vendor control transfers ([728702b](https://github.com/sigman78/dspi-web-console/commit/728702bd46b90c023852f8af97f75161af7abef2))
* **ui:** control surfaces — bind physical controls on spare GPIOs ([976e523](https://github.com/sigman78/dspi-web-console/commit/976e523a8c7124712d3e85c672522ccefa41ae4f))
* **ui:** control-interfaces panel ([e718a07](https://github.com/sigman78/dspi-web-console/commit/e718a076bab2b2a85e73785f8bd22a14ef851d95))
* **ui:** dedicated Control tab for interfaces and surfaces ([0498e28](https://github.com/sigman78/dspi-web-console/commit/0498e28bd7eb2b3306ed0b3ecbcd90a53d87c5ea))
* **ui:** latest-changes panel on the overview tab ([9dbb422](https://github.com/sigman78/dspi-web-console/commit/9dbb422a77fbe1b4964799269ca298be5148e81c))
* **ui:** source-aware input names, pair output enables, hide disabled channels ([#63](https://github.com/sigman78/dspi-web-console/issues/63)) ([ee169c5](https://github.com/sigman78/dspi-web-console/commit/ee169c5dcbba33ddfb22ba32767cec510b2bb297))
* **ui:** stage heavy config changes behind a single apply gate ([4495ba1](https://github.com/sigman78/dspi-web-console/commit/4495ba19b166866cb873cb6922800d75d0285e91))
* **ui:** surface V16 features behind capability gates ([aa34854](https://github.com/sigman78/dspi-web-console/commit/aa348549bb1555fd847aae3ad287f8f4936994a5))


### Bug Fixes

* **hero:** drive "device in use" off claim failure, drop flaky cross-tab probe ([#58](https://github.com/sigman78/dspi-web-console/issues/58)) ([38a6a34](https://github.com/sigman78/dspi-web-console/commit/38a6a340b060f05a0332f5edf13f2966fe940f17))
* **hil:** survive first contact with 1.1.5-beta hardware ([568bc26](https://github.com/sigman78/dspi-web-console/commit/568bc2677c1d1c5aa2481069588ad249f9899739))
* **linux:** grant WebUSB access via MODE 0666 (uaccess-only fails on Arch) ([#57](https://github.com/sigman78/dspi-web-console/issues/57)) ([bbf7571](https://github.com/sigman78/dspi-web-console/commit/bbf7571ca57874ef5ac9a44229e945287be0f30d))
* **notify:** silently drain the ring backlog before going live ([57c1607](https://github.com/sigman78/dspi-web-console/commit/57c1607620d579f40565d99cfd82d49e0fd34692))
* **poll:** S/PDIF cadence never fires while performance.now() &lt; interval ([48a755f](https://github.com/sigman78/dspi-web-console/commit/48a755f00fc638cf25bd394eacab12b64c760188))
* **ui:** always-swap web fonts and skeleton the tab bar until device ready ([#64](https://github.com/sigman78/dspi-web-console/issues/64)) ([aaf5e9f](https://github.com/sigman78/dspi-web-console/commit/aaf5e9f4690e92df9fddc39cb702416ba09d8b6c))
* **ui:** eliminate first-load flashes (channel width, hero blink, white page) ([#59](https://github.com/sigman78/dspi-web-console/issues/59)) ([141f3d0](https://github.com/sigman78/dspi-web-console/commit/141f3d035d60b40cc6ac6698bea4bf8fc61be9d7))


### Performance Improvements

* **autoeq:** keep DB entries out of deep reactive state ([38c85a9](https://github.com/sigman78/dspi-web-console/commit/38c85a9f47f2a29677c92b2a2000a90d1f32c758))

## [0.2.0](https://github.com/sigman78/dspi-web-console/compare/dspi-console-web-v0.1.0...dspi-console-web-v0.2.0) (2026-06-17)


### Features

* add /fw-watch firmware-tracking skill ([6553ca4](https://github.com/sigman78/dspi-web-console/commit/6553ca4b3c437280da0064c6c51302efab563c8c))
* **chrome:** active-expanded tabs; keep merged row to one line ([2c248f0](https://github.com/sigman78/dspi-web-console/commit/2c248f06a26e6b625d42b4f09514300daba4ab48))
* **chrome:** carry connection state in the brand cube; conditional status pill ([8759277](https://github.com/sigman78/dspi-web-console/commit/8759277e1fd5db97174262e8383a627cbaeb53be))
* **chrome:** ChannelRail grouped channel selector ([7f7605b](https://github.com/sigman78/dspi-web-console/commit/7f7605bbf66bb1faa13f02b7bcba36b9cd479e1f))
* **chrome:** ChannelRow selectable channel button ([af30c4a](https://github.com/sigman78/dspi-web-console/commit/af30c4a5cbe53731d73d81e9c022ab674914d042))
* **chrome:** cube-only status; tabs expand when wide; compact stats ([f35d7b5](https://github.com/sigman78/dspi-web-console/commit/f35d7b5edf5f1006fcd42d307534efa9c7dbec35))
* **chrome:** drop whole stats block at once, delay tab collapse; hide version/gh ([68e5f52](https://github.com/sigman78/dspi-web-console/commit/68e5f529c5217640d503a4702cb2858f3a9484e8))
* **chrome:** inline channel rename in the sidebar rail ([7d5cfc2](https://github.com/sigman78/dspi-web-console/commit/7d5cfc2293b55ad04597e4f85071360d38c9f48b))
* **chrome:** label the rail preset header ([faf452b](https://github.com/sigman78/dspi-web-console/commit/faf452b846f92fbaf16974556343a8003d47ca1b))
* **chrome:** make disabled channels non-selectable in the rail ([87f18c6](https://github.com/sigman78/dspi-web-console/commit/87f18c63a40b20bc950d5a89163ae2bb22004e1f))
* **chrome:** merge tab bar into the single top row ([e478326](https://github.com/sigman78/dspi-web-console/commit/e4783261bff9afce9f2be4527970783a9730741b))
* **chrome:** move active-preset chip to the channel rail header ([dd8d749](https://github.com/sigman78/dspi-web-console/commit/dd8d7494e1227121b2f8d73ee4c16b7c3ff15e58))
* **chrome:** progressive hide order for the single top row ([0e3f7b5](https://github.com/sigman78/dspi-web-console/commit/0e3f7b53cabdebc982b840463a00fd7448b4916a))
* **domain:** groupIntoPairs channel grouping helper ([786f52c](https://github.com/sigman78/dspi-web-console/commit/786f52cbed400128ffe828aa3535eb797ef94af4))
* **eq:** full sine glyph for active bypass state ([9eaac84](https://github.com/sigman78/dspi-web-console/commit/9eaac846e9c8a3d83a1a31b94893329977029ab4))
* **eq:** wave/line band bypass toggle; fix band table alignment ([23b88c4](https://github.com/sigman78/dspi-web-console/commit/23b88c4c01bfc1234a744c6593a37955810ca85a))
* **mixer:** locate the selected channel in the routing matrix ([2215f2c](https://github.com/sigman78/dspi-web-console/commit/2215f2c758e043b5485319c41c16385ba7db5b29))
* **shell:** mount ChannelRail beside tab content ([b20d1d8](https://github.com/sigman78/dspi-web-console/commit/b20d1d817032a8f0cec45d6bdb02c88d92a1de66))
* **state:** selectChannel action (set eq target + jump to EQ) ([bc1eaec](https://github.com/sigman78/dspi-web-console/commit/bc1eaecd24ef3b165e30bf9317f87eaef9863ada))


### Bug Fixes

* **chrome:** keep selected ChannelRow legible while hovered ([38c4304](https://github.com/sigman78/dspi-web-console/commit/38c4304d022f6e0a078c11ec5ba94ab4a9ff01de))
* **chrome:** keep status pill at intrinsic height in the merged bar ([cef2e76](https://github.com/sigman78/dspi-web-console/commit/cef2e76027088f2d7748be4ce02d4a37dbda0b10))
* **chrome:** keep whole rename row clickable; scope edit focus-return to keyboard ([8d5bc9c](https://github.com/sigman78/dspi-web-console/commit/8d5bc9c8c087949d6d6e6c37b056bcb659b8f2c3))
* **chrome:** remove dead-zone ring around channel select target ([b1739ee](https://github.com/sigman78/dspi-web-console/commit/b1739ee99fb88f8abe9af4f1707451e8b0fe3648))
* **eq:** align numeric band headers over their values ([204c5b7](https://github.com/sigman78/dspi-web-console/commit/204c5b7af385faa43092253d31425436e31b4bf0))
* **eq:** point channel-select copy at the left rail ([558175b](https://github.com/sigman78/dspi-web-console/commit/558175b07926e24ce71efbe5a4a87e6827abb18d))
* **fw-watch:** correct rebase-detection, dedup key, and minor skill wording ([f681500](https://github.com/sigman78/dspi-web-console/commit/f68150072d48c464eeea3d68d1f6cddda0bc5ad8))
* **fw-watch:** leave section untouched on no-op runs ([931971e](https://github.com/sigman78/dspi-web-console/commit/931971e84359762867a4b19bb49903167b02ce3c))
* **ui:** better disabled hatching ([046b664](https://github.com/sigman78/dspi-web-console/commit/046b66445b211b2e8c69f8a42acd99a1cec58195))
