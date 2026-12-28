# Candidates

New codes are published here as soon as they are found, before all checks are done. When the remaining checks are complete they move to `codes/` (the main list) and are submitted to codetables.de. If a candidate turns out to be wrong, it is removed with the reason given in the commit message.

For every candidate: the search program enumerated all codewords twice on a GPU; a second, separately written GPU program recomputed the minimum distance and the number of minimum-weight codewords. Not yet done for any candidate: a GAP or Magma run, and a check against Chen's database and other public collections of new codes. Column "BZ (CPU)" is a Brouwer-Zimmermann-type CPU program, limited to one hour per code. "Table" is the codetables.de lower bound when last checked (2026-12-28 UTC). Times are UTC. Field conventions for GF(8) and GF(9) are written at the top of each file.

| Code | Found (UTC) | Table | Min-weight codewords | Second program | BZ (CPU) | Collision check | Note |
|---|---|---|---|---|---|---|---|
| [127,15,84] over GF(8) ([file](q8_n127_k15_d84.magma)) | 2026-12-23 21:07 | 83 | 13860 | agrees | agrees | not done | also follows from [128,15,85] over GF(8) by puncturing |
| [86,15,52] over GF(8) ([file](q8_n86_k15_d52.magma)) | 2026-12-23 21:18 | 51 | 8232 | agrees | not finished within 1 hour | not done |  |
| [105,15,68] over GF(9) ([file](q9_n105_k15_d68.magma)) | 2026-12-23 21:53 | 67 | 8680 | agrees | not finished within 1 hour | not done |  |
| [65,17,33] over GF(7) ([file](q7_n65_k17_d33.magma)) | 2026-12-24 00:27 | 32 | 5568 | agrees | agrees | not done |  |
| [75,21,33] over GF(5) ([file](q5_n75_k21_d33.magma)) | 2026-12-24 03:02 | 32 | 2496 | agrees | agrees | not done |  |
| [89,21,42] over GF(5) ([file](q5_n89_k21_d42.magma)) | 2026-12-24 06:08 | 41 | 2596 | agrees | agrees | not done | also follows from [88,21,42] over GF(5) by adding a zero coordinate |
| [65,18,32] over GF(7) ([file](q7_n65_k18_d32.magma)) | 2026-12-24 11:39 | 31 | 5328 | agrees | agrees | not done |  |
| [93,21,45] over GF(5) ([file](q5_n93_k21_d45.magma)) | 2026-12-24 18:03 | 44 | 4464 | agrees | agrees | not done |  |
| [88,20,43] over GF(5) ([file](q5_n88_k20_d43.magma)) | 2026-12-24 21:25 | 42 | 8096 | agrees | agrees | not done |  |
| [88,21,42] over GF(5) ([file](q5_n88_k21_d42.magma)) | 2026-12-24 23:38 | 41 | 7744 | agrees | agrees | not done |  |
| [124,15,83] over GF(9) ([file](q9_n124_k15_d83.magma)) | 2026-12-25 01:28 | 82 | 7936 | agrees | not finished within 1 hour | not done |  |
| [50,18,22] over GF(7) ([file](q7_n50_k18_d22.magma)) | 2026-12-25 04:50 | 21 | 9864 | agrees | agrees | not done |  |
| [77,17,42] over GF(7) ([file](q7_n77_k17_d42.magma)) | 2026-12-25 10:28 | 41 | 9462 | agrees | agrees | not done |  |
| [69,17,36] over GF(7) ([file](q7_n69_k17_d36.magma)) | 2026-12-25 13:03 | 35 | 5916 | agrees | agrees | not done |  |
| [85,16,50] over GF(8) ([file](q8_n85_k16_d50.magma)) | 2026-12-25 17:59 | 49 | 8820 | agrees | not finished within 1 hour | not done |  |
| [98,20,49] over GF(5) ([file](q5_n98_k20_d49.magma)) | 2026-12-26 11:09 | 48 | 4136 | agrees | agrees | not done |  |
| [38,17,15] over GF(7) ([file](q7_n38_k17_d15.magma)) | 2026-12-26 21:43 | 14 | 13806 | agrees | not finished within 1 hour | not done |  |
| [92,17,52] over GF(7) ([file](q7_n92_k17_d52.magma)) | 2026-12-26 22:44 | 51 | 3348 | agrees | not finished within 1 hour | not done |  |
| [115,15,75] over GF(8) ([file](q8_n115_k15_d75.magma)) | 2026-12-27 02:30 | 74 | 20083 | agrees | agrees | not done |  |
| [124,21,66] over GF(5) ([file](q5_n124_k21_d66.magma)) | 2026-12-27 10:10 | 65 | 7068 | agrees | not finished within 1 hour | not done |  |
| [128,15,85] over GF(8) ([file](q8_n128_k15_d85.magma)) | 2026-12-28 13:50 | 84 | 17199 | agrees | not run | not done |  |
