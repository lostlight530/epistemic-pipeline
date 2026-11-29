# Original Independent A1 — epistemic-pipeline November 01–28 Stage source custody

- Identity: INDEPENDENT_A1; logical date 2026-11-29 Asia/Shanghai; cutoff 2026-11-28 23:59:59+08:00; human-requested independent GPT maintenance.
- Fresh main and cutoff commit `19cd3b18b1394d9864acc0f42ae12f6421a09768`; latest main commit before 2026-11-28T15:59:59Z matches current main.
- Current recovery contract `docs/03-maintenance-and-audit/independent-gpt/README.md` @ `2a877e78a6465d82124b2025e3aa5c7a868a6e6e`; manifest @ `339aacab9feaafecd76d35d489e364beee80dcbe`; cadence @ `2e4fb54e2191ca38e5688b353aef13a2c336a6c9`.
- Previous original A2 #285 merged `4a9d2cdc9647f677a42f78a572798658ad30dd95`, final head `b9d77a9e4b4b5f22baa4e988dc7653cd9ad14b52`, +129/−0; retained ledger `maintenance/frontier-research/annotations/2026-11-28_A2_MONTH_RELATION.md` @ `6dfc2d98832e702dce84eba6afdffc3db7ce3efc`.
- Previous A1 `maintenance/frontier-research/annotations/2026-11-28_A1_STAGE_SOURCE_CONTENT.md` @ `1f6cb46fa3b81e6d2c1f1422fe7ca6123012c623` and A2 both read; 80 prior A1 and 81 A2 rows exactly match cutoff tree. Prior independent audit #286 merged `19cd3b18b1394d9864acc0f42ae12f6421a09768`, body read.
- Nontruncated tree 393 blobs; November-dated and Q4 Stage sweep identifies exactly two additional paths. Zero open PR, no date-matching branch, push permission confirmed. Current-main Actions query zero runs.

## Applicable cutoff source ledger
Path and SHA equality permits inheritance of earlier source/producer evidence and its limitations, not fresh runtime proof. Line references below point to retained A1/A2 source and disposition chains.
| Source | Cutoff/current blob | Disposition and evidence basis |
|---|---|---|
| `AGENTS.md` | `0fb6ecab62c58fe62dde431040a4d8f3a2c7b19c` | INHERITED / NO_FOLLOW_UP — prior A1 L11, A2 L10; exact identity; earlier claim/evidence limits preserved. |
| `MANIFEST.yaml` | `339aacab9feaafecd76d35d489e364beee80dcbe` | INHERITED / NO_FOLLOW_UP — prior A1 L12, A2 L11; exact identity; earlier claim/evidence limits preserved. |
| `core/claim_transfer.py` | `1a5b4f59e00b7275daa8f247d4740be5fe9b1a90` | INHERITED / NO_FOLLOW_UP — prior A1 L13, A2 L12; exact identity; earlier claim/evidence limits preserved. |
| `docs/02-examples-and-contracts/CLAIM_TRANSFER_CONTRACT.md` | `1c68534cefbd0b64e7412eb2c51d06513e8c981b` | INHERITED / NO_FOLLOW_UP — prior A1 L14, A2 L13; exact identity; earlier claim/evidence limits preserved. |
| `docs/03-maintenance-and-audit/DOCUMENT_STATUS.md` | `ac4e49eaadff8485f90eabe6d621db05de33e574` | INHERITED / NO_FOLLOW_UP — prior A1 L15, A2 L14; exact identity; earlier claim/evidence limits preserved. |
| `docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md` | `f0f1fa3f78ca91c72853d5acbd6b16c19534c413` | INHERITED / NO_FOLLOW_UP — prior A1 L16, A2 L15; exact identity; earlier claim/evidence limits preserved. |
| `docs/03-maintenance-and-audit/independent-gpt/README.md` | `2a877e78a6465d82124b2025e3aa5c7a868a6e6e` | INHERITED / NO_FOLLOW_UP — prior A1 L17, A2 L16; exact identity; earlier claim/evidence limits preserved. |
| `historical-audits/01-corrections-and-errata/2026-11-01--a2-successor-retention-and-acceptance--reconciliation.md` | `7fabf59c43f888d09a78b5f62e349e1fb98cd2aa` | INHERITED / NO_FOLLOW_UP — prior A1 L18, A2 L17; exact identity; earlier claim/evidence limits preserved. |
| `historical-audits/01-corrections-and-errata/2026-11-15--epistemic-a2-date-relation-regression--forward-reconciliation.md` | `50302a437eb57e4a4fe76b94a48ebfc05b288e17` | INHERITED / NO_FOLLOW_UP — prior A1 L19, A2 L18; exact identity; earlier claim/evidence limits preserved. |
| `historical-audits/02-document-audits/2026-11-20--stage-l-claim-and-date-relation--document-audit.md` | `c7ce51365537f7c1977d09f66a3c3f89bb11577e` | INHERITED / NO_FOLLOW_UP — prior A1 L20, A2 L19; exact identity; earlier claim/evidence limits preserved. |
| `historical-audits/INDEX.md` | `a4c1dd18906efd9546e956751370c26be5863266` | INHERITED / NO_FOLLOW_UP — prior A1 L21, A2 L20; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/2026-11-08-d7-operational-continuity.md` | `ac34e145c0b6b3e7435a5bd57e772c559ea4769f` | INHERITED / NO_FOLLOW_UP — prior A1 L22, A2 L21; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/2026-11-10-d10-drift-contract-reconciliation.md` | `da6d9c6c77ed897de0f38a656e1951e41fd6f186` | INHERITED / NO_FOLLOW_UP — prior A1 L23, A2 L22; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/2026-11-14-d14-pattern-formation-audit.md` | `cada765da1d32df1e5302da419999cc8ad7ad4c1` | INHERITED / NO_FOLLOW_UP — prior A1 L24, A2 L23; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/cadence.yaml` | `2e4fb54e2191ca38e5688b353aef13a2c336a6c9` | INHERITED / NO_FOLLOW_UP — prior A1 L25, A2 L24; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-02_A1_STAGE_SOURCE_CONTENT.md` | `82c7f1afb93243fd345b8290e51ed80b6e09392c` | INHERITED / NO_FOLLOW_UP — prior A1 L26, A2 L25; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-02_A2_MONTH_RELATION.md` | `cf93f806490b4752e693b61477d8d558ba49722b` | INHERITED / NO_FOLLOW_UP — prior A1 L27, A2 L26; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-03_A1_STAGE_SOURCE_CONTENT.md` | `d656ae07ba33ffd0a7b845ed13b7d13ee296e853` | INHERITED / NO_FOLLOW_UP — prior A1 L28, A2 L27; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-03_A2_MONTH_RELATION.md` | `9a6f6c594a2e75e94c2a24fff353e61dfabecc92` | INHERITED / NO_FOLLOW_UP — prior A1 L29, A2 L28; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-04_A1_STAGE_SOURCE_CONTENT.md` | `6e26321e1d4af999c6877b747a5a5f53b32d6226` | INHERITED / NO_FOLLOW_UP — prior A1 L30, A2 L29; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-04_A2_MONTH_RELATION.md` | `3432ff11742ee223c464b0d998aee73ebd729941` | INHERITED / NO_FOLLOW_UP — prior A1 L31, A2 L30; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-05_A1_STAGE_SOURCE_CONTENT.md` | `633c3a2ca77e33d062c35239a1ae6538e0c7aac0` | INHERITED / NO_FOLLOW_UP — prior A1 L32, A2 L31; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-05_A2_MONTH_RELATION.md` | `985665991addc91df29d5abaae1deb60266c8671` | INHERITED / NO_FOLLOW_UP — prior A1 L33, A2 L32; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-06_A1A2_ORIGINAL_SEMANTIC_RECONCILIATION.md` | `e039096d6920d58a28784b77aa88d3e439d67ec8` | INHERITED / NO_FOLLOW_UP — prior A1 L34, A2 L33; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-06_A1_STAGE_SOURCE_CONTENT.md` | `60ad01fdc907a83e1c00613430cc90b799efa213` | INHERITED / NO_FOLLOW_UP — prior A1 L35, A2 L34; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-06_A2_MONTH_RELATION.md` | `be4323a8a33a9b2db947ea9a0f0287728dfdc111` | INHERITED / NO_FOLLOW_UP — prior A1 L36, A2 L35; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-06_NOV04_05_SUBSTANTIVE_LINE_GATE_RECONCILIATION.md` | `b8b9ee23df89f8ea925caca12d2d085d2079b667` | INHERITED / NO_FOLLOW_UP — prior A1 L37, A2 L36; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-07_A1_STAGE_SOURCE_CONTENT.md` | `ef8b1764dff5222b8f2898ccccf9c99392b8d5c2` | INHERITED / NO_FOLLOW_UP — prior A1 L38, A2 L37; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-07_A2_MONTH_RELATION.md` | `94a93c9d8b072e0865111bab5f3af4f47b834c08` | INHERITED / NO_FOLLOW_UP — prior A1 L39, A2 L38; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-08_A1A2_POSTMERGE_QUALITY_RECONCILIATION.md` | `91818b13a122d642a2d156f8bc095717ee9044e4` | INHERITED / NO_FOLLOW_UP — prior A1 L40, A2 L39; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-08_A1_STAGE_SOURCE_CONTENT.md` | `2b0699e6987a23dc369c34f022ebbb522a0e8379` | INHERITED / NO_FOLLOW_UP — prior A1 L41, A2 L40; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-08_A2_MONTH_RELATION.md` | `c6f39aa35ea23d589c0a53d9af9132948fa97a5b` | INHERITED / NO_FOLLOW_UP — prior A1 L42, A2 L41; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-09_A1_STAGE_SOURCE_CONTENT.md` | `9810f118ffb415d32ca75df1848fb9c84ab0ceab` | INHERITED / NO_FOLLOW_UP — prior A1 L43, A2 L42; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-09_A2_MONTH_RELATION.md` | `b4d8bfd31f0b7570a4b2f7b55bb5fdf3e8899b66` | INHERITED / NO_FOLLOW_UP — prior A1 L44, A2 L43; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-10_A1_STAGE_SOURCE_CONTENT.md` | `928285ffe5a6f79e60f3463292636ba52c076b4d` | INHERITED / NO_FOLLOW_UP — prior A1 L45, A2 L44; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-10_A2_MONTH_RELATION.md` | `82eaf36dc11b605e4171ccbe73b31a507bea08ae` | INHERITED / NO_FOLLOW_UP — prior A1 L46, A2 L45; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-10_STRICT_NOV08_NOV09_A1A2_SOURCE_ADJUDICATION.md` | `a9802aecb168952b92098854211c0681584882ea` | INHERITED / NO_FOLLOW_UP — prior A1 L47, A2 L46; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-11_A1A2_EFFECTIVE_PR_ACCEPTANCE_RECONCILIATION.md` | `799f3480f24e83a00f8cc944c0ef5771bbf0afb6` | INHERITED / NO_FOLLOW_UP — prior A1 L48, A2 L47; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-11_A1_STAGE_SOURCE_CONTENT.md` | `82073aac38fc0680cf18fa83b14f70c7aa9c4b7d` | INHERITED / NO_FOLLOW_UP — prior A1 L49, A2 L48; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-11_A2_MONTH_RELATION.md` | `6de9bbd5f91faf7ac65b0e75e9d5f4cfc45a6e76` | INHERITED / NO_FOLLOW_UP — prior A1 L50, A2 L49; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-12_A1_STAGE_SOURCE_CONTENT.md` | `63abad91ca0826efffa46923d7cfa9bb67547ac9` | INHERITED / NO_FOLLOW_UP — prior A1 L51, A2 L50; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-12_A2_MONTH_RELATION.md` | `1a253f3192e6456068d2e309f74512ba183a76f3` | INHERITED / NO_FOLLOW_UP — prior A1 L52, A2 L51; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-13_A1_STAGE_SOURCE_CONTENT.md` | `ffb7bd7f5ab9e898a3723a142f026cf5c21119bf` | INHERITED / NO_FOLLOW_UP — prior A1 L53, A2 L52; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-13_A2_MONTH_RELATION.md` | `d8a26e5236157a525ce0605caa9c2c83afbb6e33` | INHERITED / NO_FOLLOW_UP — prior A1 L54, A2 L53; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-14_A1_STAGE_SOURCE_CONTENT.md` | `0f14d7d8006a4ea9bac5dfd50805815b167baee1` | INHERITED / NO_FOLLOW_UP — prior A1 L55, A2 L54; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-14_A2_MONTH_RELATION.md` | `b254437ebd8dda77ddccdcef5049c93b8fc8be9d` | INHERITED / NO_FOLLOW_UP — prior A1 L56, A2 L55; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-15_A1_STAGE_SOURCE_CONTENT.md` | `d916e0172ca467a0ad63c2980a631810ea0b2a13` | INHERITED / NO_FOLLOW_UP — prior A1 L57, A2 L56; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-15_A2_MONTH_RELATION.md` | `7ca57bf4db8b9e476914b11bd8c20ef69ab2f239` | INHERITED / NO_FOLLOW_UP — prior A1 L58, A2 L57; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-16_A1_STAGE_SOURCE_CONTENT.md` | `5c7951f385a00449fb89062027f36526089d50a0` | INHERITED / NO_FOLLOW_UP — prior A1 L59, A2 L58; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-16_A2_MONTH_RELATION.md` | `70ed1c3db913f66b1226741484c4cec7929e686b` | INHERITED / NO_FOLLOW_UP — prior A1 L60, A2 L59; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-17_A1_STAGE_SOURCE_CONTENT.md` | `d75aca564f78e5c6245c576bce0cc499d00d3930` | INHERITED / NO_FOLLOW_UP — prior A1 L61, A2 L60; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-17_A2_MONTH_RELATION.md` | `61570301479ea2d5e5b05509ec5bc2e8febd5007` | INHERITED / NO_FOLLOW_UP — prior A1 L62, A2 L61; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-18_A1_STAGE_SOURCE_CONTENT.md` | `d35f6268ef5fb4cbf11f1cbf8175a1308359e94d` | INHERITED / NO_FOLLOW_UP — prior A1 L63, A2 L62; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-18_A2_MONTH_RELATION.md` | `731aae10d1f1e583f84d0aadd4971eba0c643144` | INHERITED / NO_FOLLOW_UP — prior A1 L64, A2 L63; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-19_A1_STAGE_SOURCE_CONTENT.md` | `ccfff9c8ed8797fb0532459ad7d144934616f0ff` | INHERITED / NO_FOLLOW_UP — prior A1 L65, A2 L64; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-19_A2_MONTH_RELATION.md` | `76d23665a5115af5823fc4d3e5c0161c613680d2` | INHERITED / NO_FOLLOW_UP — prior A1 L66, A2 L65; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-20_A1_STAGE_SOURCE_CONTENT.md` | `f9d7dd8c6c5c8831d8741b5d2a4c27ab0b91ea58` | INHERITED / NO_FOLLOW_UP — prior A1 L67, A2 L66; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-20_A2_MONTH_RELATION.md` | `2acc3ecb93c627a521433aeed168abfa897ac4b2` | INHERITED / NO_FOLLOW_UP — prior A1 L68, A2 L67; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-21_A1_STAGE_SOURCE_CONTENT.md` | `99c27fea5b899cc4bc5f7daf65fbbedbe1bead3a` | INHERITED / NO_FOLLOW_UP — prior A1 L69, A2 L68; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-21_A2_MONTH_RELATION.md` | `3c20671abf25fc58e5d8e08455c430ca26389a87` | INHERITED / NO_FOLLOW_UP — prior A1 L70, A2 L69; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-22_A1_STAGE_SOURCE_CONTENT.md` | `66a7b55e7b4ed2962a410f8df4df54ae9b464838` | INHERITED / NO_FOLLOW_UP — prior A1 L71, A2 L70; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-22_A2_MONTH_RELATION.md` | `42a4c0c1039b2a04516e54c91b2d7ac3d2951bfe` | INHERITED / NO_FOLLOW_UP — prior A1 L72, A2 L71; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-23_A1_STAGE_SOURCE_CONTENT.md` | `8d3467a90ff4121c9430684c9d9f177008c646a2` | INHERITED / NO_FOLLOW_UP — prior A1 L73, A2 L72; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-23_A2_MONTH_RELATION.md` | `d19bfe4efc9583273494a0ca23620a7574af6873` | INHERITED / NO_FOLLOW_UP — prior A1 L74, A2 L73; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-24_A1_STAGE_SOURCE_CONTENT.md` | `27af9bc93774d366d94acfde48db92ed77e8017b` | INHERITED / NO_FOLLOW_UP — prior A1 L75, A2 L74; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-24_A2_MONTH_RELATION.md` | `fec950f7dc1d53e90927c61f614bde44a89f183f` | INHERITED / NO_FOLLOW_UP — prior A1 L76, A2 L75; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-25_A1_STAGE_SOURCE_CONTENT.md` | `b2f89163218b8cb28feaca5f35832539fc428761` | INHERITED / NO_FOLLOW_UP — prior A1 L77, A2 L76; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-25_A2_MONTH_RELATION.md` | `f92ddf2cc3db426690ce5690f2041aa7d935ad50` | INHERITED / NO_FOLLOW_UP — prior A1 L78, A2 L77; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-26_A1_STAGE_SOURCE_CONTENT.md` | `3f867dbe0b73fa0943de12db00de292ffaccf310` | INHERITED / NO_FOLLOW_UP — prior A1 L79, A2 L78; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/stage-l-2026-q4/CONTRIBUTOR_STATEMENT.md` | `750ab55a1d1d487dc073a8f3f2f2c51e3676b2f2` | INHERITED / NO_FOLLOW_UP — prior A1 L80, A2 L79; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/stage-l-2026-q4/EVIDENCE_CHART.md` | `d6f39ef3861bff6567cb9abab03143fdb5fc9185` | INHERITED / NO_FOLLOW_UP — prior A1 L81, A2 L80; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/stage-l-2026-q4/L1_OPENAIAGENTSPYTHON_V0240.md` | `74528de0b79ca0ccffc634d4a894bc5fc7b1c224` | INHERITED / NO_FOLLOW_UP — prior A1 L82, A2 L81; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/stage-l-2026-q4/MONTH_2026_10_RECONSTRUCTION.md` | `0b104ad99e93c71cff7a86b6c2b13788278cb467` | INHERITED / NO_FOLLOW_UP — prior A1 L83, A2 L82; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/stage-l-2026-q4/RESEARCH_REVIEW.md` | `45728146f375e48082fe840349bf44df902cc356` | INHERITED / NO_FOLLOW_UP — prior A1 L84, A2 L83; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md` | `f13e5723679162b6a3ed3cda89cd4a65d39771e8` | INHERITED / NO_FOLLOW_UP — prior A1 L85, A2 L84; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/stage-l-2026-q4/STAGE_BRIEF.md` | `a61af40d2f52e5d83293a4e4e323e0c9f1c57d2b` | INHERITED / NO_FOLLOW_UP — prior A1 L86, A2 L85; exact identity; earlier claim/evidence limits preserved. |
| `tests/test_cross_repo_contract.py` | `bde1cc51d8312421222e7baa0dbbe228b1a26c30` | INHERITED / NO_FOLLOW_UP — prior A1 L87, A2 L86; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-26_A2_MONTH_RELATION.md` | `b19ed83822dfb8366d1e8dcfe96b7d72567621c7` | INHERITED / NO_FOLLOW_UP — prior A1 L88, A2 L87; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-27_A1_STAGE_SOURCE_CONTENT.md` | `4d7bb24412c417790b724b63cf502dd23c2aa75f` | INHERITED / NO_FOLLOW_UP — prior A1 L89, A2 L88; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-27_A2_MONTH_RELATION.md` | `2d8a979ede55975abf8982bf296d07f0d8588638` | INHERITED / NO_FOLLOW_UP — prior A1 L90, A2 L89; exact identity; earlier claim/evidence limits preserved. |
| `maintenance/frontier-research/annotations/2026-11-28_A1_STAGE_SOURCE_CONTENT.md` | `1f6cb46fa3b81e6d2c1f1422fe7ca6123012c623` | APPEND_RELATION — prior A2 L90; original A1 maintenance receipt retained, not a new experiment. |
| `maintenance/frontier-research/annotations/2026-11-28_A2_MONTH_RELATION.md` | `6dfc2d98832e702dce84eba6afdffc3db7ce3efc` | APPEND_RELATION — original #285 actual merge and full retained month relation. |
| `historical-audits/03-stage-and-period-audits/2026-11-28--operational-run--audit.md` | `371abceb72fc8dfb8262986f259285904e8cfe46` | APPEND_RELATION — #286 actual merge; separate PARTIAL operational audit. |

## Stage applicability and claim boundaries
- Stage L Q4 Oct01–Dec31 IN_PROGRESS; 7 retained Stage owner files. Stage brief is post-selection reconstruction with Oct19 source cutoff; no new Stage owner or close trigger identified in cutoff tree.
- Earlier August engineering stage closed; static manifest reconciliation as_of is not a daily execution date. No daily Stage research required by calendar alone.
- Agents SDK v0.24.0 is one source family, covering release-described pending-approval compaction and MCP annotations. Neither a documented approval state nor annotation metadata is an authority or effect receipt.
- Compaction is a candidate state-continuity mechanism: an unresolved approval may survive context replacement, but persistence, denial, revocation and retry require exact run/checkpoint identities and independently observed behavior.
- A trace entry is an observation of an instrumented path, not a proof of an authorized durable effect. Absence of such a receipt is UNKNOWN, not a confirmed negative effect.
- Claim transfer is not receiver acceptance; evidence link is not sufficiency; heuristic score is not probability. The existing shape repair remains a distinct implementation event, not new scientific or runtime evidence.
- No new local execution or external SDK reproduction; no source-strength upgrade from exact custody. Earlier source date-relation correction remains separate and original historical observations remain intact.
- Nov28 audit records original A1 +128 and A2 +129 separately, both merged; exact custody supported, scientific/runtime verification PARTIAL. Do not reinterpret its pending author-time delivery statements as current unmerged status.
- Oct31 original A2 +80 remains numeric NOT_MET, successor #196 +239 and cleanup #198 separate; current owner retention cannot retroactively change original additions.
- D7/D10/D14 original identities and D14 provisional cutoff retained; D30, November final, Q4 close NOT_DUE. No periodic execution performed.
- No confirmed defect in scoped source custody; no mutation of correct source or historical files.

## Dispositions by proof obligation
| Surface | Decision | Missing or future evidence |
|---|---|---|
| Stage source set | NO_FOLLOW_UP / SOURCE_BOUNDED | Eligible new release with exact version, source and event dates |
| Pending approval compaction | INHERITED / UNKNOWN local effect | Pinned SDK, pending/denied/approved and interrupted controls, persistent checkpoint |
| MCP annotations | INHERITED / UNKNOWN authority | Separate permission, effect and receiver receipts |
| Claim transfer and audit | INHERITED | Receiver adjudication and source entailment, not transport success |
| Original A2 #285 | APPEND_RELATION | Preserve actual merged head and prior source claims |
| Operational audit #286 | APPEND_RELATION / PARTIAL | Independent historical logs and exact-revision verification |
| Current local scanner | NOT_EXECUTED | Checkout, command, revision, stdout/stderr and exit |

## Acceptance
- TASK_COMPLETENESS: 83 identified applicable cutoff paths; 81 exact inherited source/receipt rows plus two new maintenance records; scientific/runtime verification PARTIAL.
- SEMANTIC_QUALITY: bounded source custody and real historical relationship decisions, no invented execution.
- NUMERIC_GATE: Draft additions independently measured; final original merged version pending.
- EXECUTION_VALIDATION: prior A1/A2 ledgers and PRs, exact cutoff tree, governing contract, manifest/cadence, Stage brief, audit and Actions metadata inspected. Full local checks and external trials NOT_EXECUTED.
- DELIVERY / MAIN_RETENTION: original isolated Draft; approval, merge and fresh readback pending.
- DEPENDENCY: A2 gated on actual original A1 merge and fresh main. No Native, Periodic or Governance credit.
