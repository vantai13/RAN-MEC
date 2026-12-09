The v07 raw rescore verifies fixed expiry 159/324 and 21,978 misses, compared with 159/324 and 21,969 misses at 1ms. Both same SLA labels on each matched episode. Incumbent 159/324 and 23,398 misses; 1 win and 1 loss against fixed expiry.

### PANEL mixed / expiry
arm  n gate-on SLO wins losses p misses old harm rival harm rival delta early<348 overlap overlap3 new-overlap earlyPRBslots req-median apply-median paired-advance-n
incumbent 108 36 52 0 1 1.0 8180 0 0 0 0 0 0 0 0 None None 0
expiry 108 36 53 0 0 1.0 7493 0 0 0 0 0 0 0 0 347.99999 348.0 0
local_expiry 108 36 53 0 0 1.0 7478 0 0 0 2 1 1 1 24 347.99999 348.0 2
ideal 108 36 54 1 0 0.5 7471 0 0 0 10 2 2 2 372 346.99999 347.0 10
rtt0 108 36 54 1 0 0.5 7471 0 0 0 10 2 2 2 372 346.99999 347.0 10
rtt500 108 36 54 1 0 0.5 7471 0 0 0 10 2 2 2 372 346.99999 347.0 10
rtt1000 108 36 54 1 0 0.5 7471 0 0 0 10 2 2 2 372 346.99999 347.0 10
rtt2000 108 36 54 1 0 0.5 7471 0 0 0 9 2 2 2 300 347.49999 347.5 9
rtt4000 108 36 54 1 0 0.5 7472 0 0 0 9 2 2 2 252 347.49999 347.5 9
rtt8000 108 36 53 0 0 1.0 7478 0 0 0 6 1 1 1 120 347.99999 348.0 6
lost 108 36 53 0 0 1.0 7478 0 0 0 2 1 1 1 24 347.99999 348.0 2
mac0 108 36 54 1 0 0.5 7367 0 0 0 16 7 7 7 912 342.99999 343.0 16
mac2 108 36 54 1 0 0.5 7460 0 0 0 13 4 4 4 564 344.99999 345.0 13

### PANEL mixed / local_expiry
arm  n gate-on SLO wins losses p misses old harm rival harm rival delta early<348 overlap overlap3 new-overlap earlyPRBslots req-median apply-median paired-advance-n
incumbent 108 36 52 0 1 1.0 8180 0 0 0 0 NA NA None 0 None None 0
expiry 108 36 53 0 0 1.0 7493 0 0 0 0 NA NA None 0 347.99999 348.0 0
local_expiry 108 36 53 0 0 1.0 7478 0 0 0 2 NA NA None 24 347.99999 348.0 0
ideal 108 36 54 1 0 0.5 7471 0 0 0 10 NA NA None 372 346.99999 347.0 9
rtt0 108 36 54 1 0 0.5 7471 0 0 0 10 NA NA None 372 346.99999 347.0 9
rtt500 108 36 54 1 0 0.5 7471 0 0 0 10 NA NA None 372 346.99999 347.0 9
rtt1000 108 36 54 1 0 0.5 7471 0 0 0 10 NA NA None 372 346.99999 347.0 9
rtt2000 108 36 54 1 0 0.5 7471 0 0 0 9 NA NA None 300 347.49999 347.5 8
rtt4000 108 36 54 1 0 0.5 7472 0 0 0 9 NA NA None 252 347.49999 347.5 7
rtt8000 108 36 53 0 0 1.0 7478 0 0 0 6 NA NA None 120 347.99999 348.0 4
lost 108 36 53 0 0 1.0 7478 0 0 0 2 NA NA None 24 347.99999 348.0 0
mac0 108 36 54 1 0 0.5 7367 0 0 0 16 NA NA None 912 342.99999 343.0 15
mac2 108 36 54 1 0 0.5 7460 0 0 0 13 NA NA None 564 344.99999 345.0 12

Control and timing for fixed expiry comparison
incumbent bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 345.999999 episodes request but no grant 0 all-time target/rival PRB-slots 411680 548344 at-risk new IDs rescued in pairs and submitted in early slot 0
expiry bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 411932 548054 at-risk new IDs rescued in pairs and submitted in early slot 0
local_expiry bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 411916 548070 at-risk new IDs rescued in pairs and submitted in early slot 0
ideal bytes 45904 scans 6089 IDs examined 213040 median per-episode mean scan ns 2758.853441295547 median reply minus settled ms (open gate) 0.0 median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 412168 547818 at-risk new IDs rescued in pairs and submitted in early slot 0
rtt0 bytes 45904 scans 3021 IDs examined 104781 median per-episode mean scan ns 3172.900895140665 median reply minus settled ms (open gate) 0.000102 median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 412168 547818 at-risk new IDs rescued in pairs and submitted in early slot 0
rtt500 bytes 45904 scans 2913 IDs examined 102352 median per-episode mean scan ns 3346.375 median reply minus settled ms (open gate) 0.250102 median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 412168 547818 at-risk new IDs rescued in pairs and submitted in early slot 0
rtt1000 bytes 45904 scans 2805 IDs examined 99890 median per-episode mean scan ns 3394.767441860465 median reply minus settled ms (open gate) 0.500102 median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 412168 547818 at-risk new IDs rescued in pairs and submitted in early slot 0
rtt2000 bytes 45904 scans 2589 IDs examined 94966 median per-episode mean scan ns 3347.346153846154 median reply minus settled ms (open gate) 1.000102 median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 412096 547890 at-risk new IDs rescued in pairs and submitted in early slot 0
rtt4000 bytes 45904 scans 2157 IDs examined 83305 median per-episode mean scan ns 3483.911111111111 median reply minus settled ms (open gate) 2.000102 median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 412048 547938 at-risk new IDs rescued in pairs and submitted in early slot 0
rtt8000 bytes 45904 scans 1377 IDs examined 58522 median per-episode mean scan ns 4332.1 median reply minus settled ms (open gate) 4.000102 median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 411964 548022 at-risk new IDs rescued in pairs and submitted in early slot 0
lost bytes 45904 scans 2805 IDs examined 99890 median per-episode mean scan ns 3300.863636363636 median reply minus settled ms (open gate) None median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 411916 548070 at-risk new IDs rescued in pairs and submitted in early slot 0
mac0 bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 412542 547444 at-risk new IDs rescued in pairs and submitted in early slot 21
mac2 bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 345.999999 episodes request but no grant 18 all-time target/rival PRB-slots 412310 547676 at-risk new IDs rescued in pairs and submitted in early slot 1
Split (fading/old burst age shift/new burst shift/old added packets): EPA/0/0/32 {'expiry': [18, 29, 0, 0, 0, 0, 0], 'ideal': [18, 30, 1, 0, -22, 6, 2], 'rtt1000': [18, 30, 1, 0, -22, 6, 2], 'rtt8000': [18, 29, 0, 0, -15, 3, 1], 'mac0': [18, 30, 1, 0, -75, 8, 4]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/0/0/32 {'expiry': [18, 24, 0, 0, 0, 0, 0], 'ideal': [18, 24, 0, 0, 0, 4, 0], 'rtt1000': [18, 24, 0, 0, 0, 4, 0], 'rtt8000': [18, 24, 0, 0, 0, 3, 0], 'mac0': [18, 24, 0, 0, -51, 8, 3]}

### PANEL sensitivity / expiry
arm  n gate-on SLO wins losses p misses old harm rival harm rival delta early<348 overlap overlap3 new-overlap earlyPRBslots req-median apply-median paired-advance-n
incumbent 324 255 130 0 4 1.0 28165 0 0 0 0 0 0 0 0 None None 0
expiry 324 255 134 0 0 1.0 23680 0 0 0 0 0 0 0 0 347.99999 348.0 0
local_expiry 324 255 134 0 0 1.0 23628 0 0 0 7 4 4 4 84 347.99999 348.0 7
ideal 324 255 137 3 0 0.125 23497 0 0 0 79 17 17 17 3216 346.99999 346.0 79
rtt1000 324 255 137 3 0 0.125 23497 0 0 0 79 17 17 17 3216 346.99999 346.0 79
rtt8000 324 255 134 0 0 1.0 23640 0 0 0 29 6 6 6 672 347.99999 348.0 29
mac0 324 255 144 10 0 0.0009766 22612 0 0 0 112 49 49 49 6216 343.99999 343.5 112

### PANEL sensitivity / local_expiry
arm  n gate-on SLO wins losses p misses old harm rival harm rival delta early<348 overlap overlap3 new-overlap earlyPRBslots req-median apply-median paired-advance-n
incumbent 324 255 130 0 4 1.0 28165 0 0 0 0 NA NA None 0 None None 0
expiry 324 255 134 0 0 1.0 23680 0 0 0 0 NA NA None 0 347.99999 348.0 0
local_expiry 324 255 134 0 0 1.0 23628 0 0 0 7 NA NA None 84 347.99999 348.0 0
ideal 324 255 137 3 0 0.125 23497 0 0 0 79 NA NA None 3216 346.99999 346.0 78
rtt1000 324 255 137 3 0 0.125 23497 0 0 0 79 NA NA None 3216 346.99999 346.0 78
rtt8000 324 255 134 0 0 1.0 23640 0 0 0 29 NA NA None 672 347.99999 348.0 25
mac0 324 255 144 10 0 0.0009766 22612 0 0 0 112 NA NA None 6216 343.99999 343.5 112

Control and timing for fixed expiry comparison
incumbent bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 344.999999 episodes request but no grant 0 all-time target/rival PRB-slots 1250634 1652244 at-risk new IDs rescued in pairs and submitted in early slot 0
expiry bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 344.999999 episodes request but no grant 127 all-time target/rival PRB-slots 1254612 1648266 at-risk new IDs rescued in pairs and submitted in early slot 0
local_expiry bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 344.999999 episodes request but no grant 127 all-time target/rival PRB-slots 1254526 1648352 at-risk new IDs rescued in pairs and submitted in early slot 0
ideal bytes 141952 scans 23813 IDs examined 782589 median per-episode mean scan ns 2245.382132132132 median reply minus settled ms (open gate) 0.0 median settled ms (open gate) 344.999999 episodes request but no grant 127 all-time target/rival PRB-slots 1257256 1645622 at-risk new IDs rescued in pairs and submitted in early slot 18
rtt1000 bytes 141952 scans 10694 IDs examined 354604 median per-episode mean scan ns 2807.8829611248966 median reply minus settled ms (open gate) 0.500102 median settled ms (open gate) 344.999999 episodes request but no grant 127 all-time target/rival PRB-slots 1257256 1645622 at-risk new IDs rescued in pairs and submitted in early slot 18
rtt8000 bytes 141952 scans 6242 IDs examined 258597 median per-episode mean scan ns 3420.2833333333333 median reply minus settled ms (open gate) 4.000102 median settled ms (open gate) 344.999999 episodes request but no grant 127 all-time target/rival PRB-slots 1254922 1647956 at-risk new IDs rescued in pairs and submitted in early slot 0
mac0 bytes 0 scans 0 IDs examined 0 median per-episode mean scan ns None median reply minus settled ms (open gate) None median settled ms (open gate) 344.999999 episodes request but no grant 127 all-time target/rival PRB-slots 1258918 1643960 at-risk new IDs rescued in pairs and submitted in early slot 201
Split (fading/old burst age shift/new burst shift/old added packets): EPA/0/0/32 {'expiry': [18, 9, 0, 0, 0, 0, 0], 'ideal': [18, 9, 0, 0, 0, 6, 0], 'rtt1000': [18, 9, 0, 0, 0, 6, 0], 'rtt8000': [18, 9, 0, 0, 0, 2, 0], 'mac0': [18, 9, 0, 0, -86, 9, 3]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/0/0/32 {'expiry': [18, 8, 0, 0, 0, 0, 0], 'ideal': [18, 8, 0, 0, -7, 6, 2], 'rtt1000': [18, 8, 0, 0, -7, 6, 2], 'rtt8000': [18, 8, 0, 0, -13, 3, 1], 'mac0': [18, 8, 0, 0, -90, 8, 4]}
Split (fading/old burst age shift/new burst shift/old added packets): EPA/2/0/32 {'expiry': [18, 10, 0, 0, 0, 0, 0], 'ideal': [18, 10, 0, 0, -29, 8, 2], 'rtt1000': [18, 10, 0, 0, -29, 8, 2], 'rtt8000': [18, 10, 0, 0, 0, 2, 0], 'mac0': [18, 12, 2, 0, -133, 9, 3]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/2/0/32 {'expiry': [18, 8, 0, 0, 0, 0, 0], 'ideal': [18, 8, 0, 0, -35, 7, 3], 'rtt1000': [18, 8, 0, 0, -35, 7, 3], 'rtt8000': [18, 8, 0, 0, -7, 4, 2], 'mac0': [18, 10, 2, 0, -150, 9, 5]}
Split (fading/old burst age shift/new burst shift/old added packets): EPA/4/0/32 {'expiry': [1, 4, 0, 0, 0, 0, 0], 'ideal': [1, 4, 0, 0, 0, 1, 0], 'rtt1000': [1, 4, 0, 0, 0, 1, 0], 'rtt8000': [1, 4, 0, 0, 0, 1, 0], 'mac0': [1, 4, 0, 0, 0, 1, 0]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/4/0/32 {'expiry': [2, 4, 0, 0, 0, 0, 0], 'ideal': [2, 4, 0, 0, -19, 1, 1], 'rtt1000': [2, 4, 0, 0, -19, 1, 1], 'rtt8000': [2, 4, 0, 0, -13, 1, 1], 'mac0': [2, 4, 0, 0, -30, 1, 1]}
Split (fading/old burst age shift/new burst shift/old added packets): EPA/0/-8/32 {'expiry': [18, 4, 0, 0, 0, 0, 0], 'ideal': [18, 4, 0, 0, 0, 2, 0], 'rtt1000': [18, 4, 0, 0, 0, 2, 0], 'rtt8000': [18, 4, 0, 0, 0, 0, 0], 'mac0': [18, 4, 0, 0, -12, 6, 3]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/0/-8/32 {'expiry': [18, 4, 0, 0, 0, 0, 0], 'ideal': [18, 4, 0, 0, 0, 2, 0], 'rtt1000': [18, 4, 0, 0, 0, 2, 0], 'rtt8000': [18, 4, 0, 0, 0, 0, 0], 'mac0': [18, 4, 0, 0, -2, 5, 3]}
Split (fading/old burst age shift/new burst shift/old added packets): EPA/0/-4/32 {'expiry': [18, 7, 0, 0, 0, 0, 0], 'ideal': [18, 7, 0, 0, 0, 5, 0], 'rtt1000': [18, 7, 0, 0, 0, 5, 0], 'rtt8000': [18, 7, 0, 0, 0, 1, 0], 'mac0': [18, 8, 1, 0, -13, 7, 2]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/0/-4/32 {'expiry': [18, 6, 0, 0, 0, 0, 0], 'ideal': [18, 6, 0, 0, 0, 4, 0], 'rtt1000': [18, 6, 0, 0, 0, 4, 0], 'rtt8000': [18, 6, 0, 0, 0, 1, 0], 'mac0': [18, 6, 0, 0, -13, 7, 3]}
Split (fading/old burst age shift/new burst shift/old added packets): EPA/0/4/32 {'expiry': [18, 9, 0, 0, 0, 0, 0], 'ideal': [18, 9, 0, 0, 0, 6, 0], 'rtt1000': [18, 9, 0, 0, 0, 6, 0], 'rtt8000': [18, 9, 0, 0, 0, 2, 0], 'mac0': [18, 9, 0, 0, -117, 9, 3]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/0/4/32 {'expiry': [18, 8, 0, 0, 0, 0, 0], 'ideal': [18, 8, 0, 0, 12, 5, 1], 'rtt1000': [18, 8, 0, 0, 12, 5, 1], 'rtt8000': [18, 8, 0, 0, 0, 2, 0], 'mac0': [18, 8, 0, 0, -95, 8, 4]}
Split (fading/old burst age shift/new burst shift/old added packets): EPA/0/8/32 {'expiry': [18, 9, 0, 0, 0, 0, 0], 'ideal': [18, 9, 0, 0, 0, 5, 0], 'rtt1000': [18, 9, 0, 0, 0, 5, 0], 'rtt8000': [18, 9, 0, 0, 0, 1, 0], 'mac0': [18, 9, 0, 0, -42, 8, 3]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/0/8/32 {'expiry': [18, 8, 0, 0, 0, 0, 0], 'ideal': [18, 8, 0, 0, 3, 4, 1], 'rtt1000': [18, 8, 0, 0, 3, 4, 1], 'rtt8000': [18, 8, 0, 0, 0, 1, 0], 'mac0': [18, 8, 0, 0, -80, 7, 4]}
Split (fading/old burst age shift/new burst shift/old added packets): EPA/0/0/16 {'expiry': [0, 10, 0, 0, 0, 0, 0], 'ideal': [0, 10, 0, 0, 0, 0, 0], 'rtt1000': [0, 10, 0, 0, 0, 0, 0], 'rtt8000': [0, 10, 0, 0, 0, 0, 0], 'mac0': [0, 10, 0, 0, 0, 0, 0]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/0/0/16 {'expiry': [0, 8, 0, 0, 0, 0, 0], 'ideal': [0, 8, 0, 0, 0, 0, 0], 'rtt1000': [0, 8, 0, 0, 0, 0, 0], 'rtt8000': [0, 8, 0, 0, 0, 0, 0], 'mac0': [0, 8, 0, 0, 0, 0, 0]}
Split (fading/old burst age shift/new burst shift/old added packets): EPA/0/0/24 {'expiry': [18, 10, 0, 0, 0, 0, 0], 'ideal': [18, 11, 1, 0, -53, 9, 3], 'rtt1000': [18, 11, 1, 0, -53, 9, 3], 'rtt8000': [18, 10, 0, 0, 0, 4, 0], 'mac0': [18, 13, 3, 0, -97, 9, 3]}
Split (fading/old burst age shift/new burst shift/old added packets): EVA/0/0/24 {'expiry': [18, 8, 0, 0, 0, 0, 0], 'ideal': [18, 10, 2, 0, -55, 8, 4], 'rtt1000': [18, 10, 2, 0, -55, 8, 4], 'rtt8000': [18, 8, 0, 0, -7, 4, 2], 'mac0': [18, 10, 2, 0, -108, 9, 5]}
