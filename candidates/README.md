# Candidates

New codes are published here as soon as they are found, before all checks are done. When the remaining checks are complete they move to `codes/` (the main list) and are submitted to codetables.de. If a candidate turns out to be wrong, it is removed with the reason given in the commit message.

For every candidate: the search program enumerated all codewords twice on a GPU; a second, separately written GPU program recomputed the minimum distance and the number of minimum-weight codewords. Not yet done for any candidate: a GAP or Magma run, and a check against Chen's database and other public collections of new codes. Column "BZ (CPU)" is a Brouwer-Zimmermann-type CPU program, limited to one hour per code. "Table" is the codetables.de lower bound when last checked (2026-12-29 UTC). Times are UTC. Field conventions for GF(8) and GF(9) are written at the top of each file.

| Code | Found (UTC) | Table | Min-weight codewords | Second program | BZ (CPU) | Collision check | Note |
|---|---|---|---|---|---|---|---|
| [79,15,43] over GF(5) ([file](q5_n79_k15_d43.magma)) | 2026-12-28 20:10 | 42 | 4836 | agrees | agrees | not done |  |
| [99,17,54] over GF(5) ([file](q5_n99_k17_d54.magma)) | 2026-12-28 21:39 | 53 | 5016 | agrees | agrees | not done |  |
| [79,19,38] over GF(5) ([file](q5_n79_k19_d38.magma)) | 2026-12-28 23:37 | 37 | 7020 | agrees | agrees | not done |  |
| [121,13,84] over GF(9) ([file](q9_n121_k13_d84.magma)) | 2026-12-29 05:23 | 83 | 10880 | agrees | agrees | not done |  |
| [82,14,49] over GF(7) ([file](q7_n82_k14_d49.magma)) | 2026-12-29 05:59 | 48 | 3840 | agrees | agrees | not done |  |
| [88,18,45] over GF(5) ([file](q5_n88_k18_d45.magma)) | 2026-12-29 06:08 | 44 | 4400 | agrees | agrees | not done |  |
| [78,17,40] over GF(5) ([file](q5_n78_k17_d40.magma)) | 2026-12-29 07:47 | 39 | 8112 | agrees | agrees | not done |  |
