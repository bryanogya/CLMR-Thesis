# Audit Arsitektur Sistem

Arsitektur Chapter III membedakan rancangan fisik berbasis kamera–ArUco dari evaluasi simulasi berbasis state PyBullet. Jalur kamera, deteksi marker, estimasi pose, transformasi koordinat, controller, aktuator, dan observasi berikutnya dicatat pada `W8C2C_architecture_dataflow_register.csv`.

## Temuan yang terverifikasi

- Simulator menyediakan pose ground truth untuk evaluasi Monte Carlo; kamera tidak digunakan dalam loop simulasi.
- ArUco adalah sumber pose fisik yang direncanakan, bukan koreksi bagi encoder atau odometri.
- Encoder roda, wheel odometry, dan sensor fusion berbasis odometri tidak digunakan.
- DLM dan BSC digunakan sebagai controller alternatif pada antarmuka evaluasi yang sama.

## Ketidakkonsistenan yang memerlukan keputusan

Diagram `fig:software_architecture` memberi label `PWM (v, \delta)` pada koneksi controller–driver. Secara semantik, $(v,\delta)$ adalah perintah tingkat tinggi, sedangkan PWM adalah keluaran konversi aktuator. Usulan aman untuk W9 adalah mengganti label tersebut menjadi `Perintah v dan \delta` dan menambahkan node konversi PWM jika arsitektur fisik benar-benar mengimplementasikannya. Perubahan node/arah sinyal tidak dimasukkan ke `bab3.tex` karena memerlukan persetujuan pengguna dan bukti implementasi komunikasi.

Lokasi eksekusi controller dan protokol komunikasi UDP disebut dalam narasi, tetapi bukti implementasi fisik yang dapat diaudit tidak tersedia di scope ini. Statusnya tetap `PROPOSED` atau `NOT_VERIFIABLE`, bukan terverifikasi fisik.
