# BAB IV

## HASIL DAN PEMBAHASAN

## 4.2 Hasil Simulasi

### 4.2.1 Konfigurasi dan Validasi Model Simulasi

#### Representasi Model Robot

Simulasi digunakan untuk mengevaluasi perilaku pengendali pada *car-like mobile robot* (CLMR) yang direkonstruksi dari model CAD. Pada perumusan pengendali, CLMR direpresentasikan dengan model kinematik sepeda. Titik acuan model tersebut adalah titik tengah gandar belakang, sehingga pose, kecepatan longitudinal, kecepatan sudut, dan sudut kemudi virtual dirumuskan terhadap titik yang sama. Simulasi menggunakan model benda tegar berbanyak-badan dalam format URDF yang memuat badan robot, roda, sambungan kemudi, sambungan roda, massa, inersia, serta interaksi dengan lantai dan arena.

Kedua representasi tersebut memiliki fungsi berbeda. Model kinematik digunakan untuk menyusun hukum kontrol, sedangkan model URDF hasil rekonstruksi CAD digunakan untuk menghitung respons benda tegar terhadap perintah pengendali. Model URDF tidak diperlakukan sebagai *digital twin* yang telah terkalibrasi sepenuhnya. Parameter gesekan dan aktuator merupakan parameter simulasi dan belum divalidasi terhadap pengukuran robot fisik.

Dimensi nominal yang dicantumkan pada Bab 3 dibedakan dari ukuran geometris yang dihitung kembali dari URDF. Nilai yang tidak tersedia sebagai satu ukuran skalar dari audit URDF tidak dipaksakan menjadi angka baru.

**Tabel 4.1. Parameter fisik model CLMR pada simulasi**
`\label{tab:parameter_fisik_simulasi}`

| Parameter | Nilai nominal | Nilai CAD/URDF yang digunakan | Keterangan |
|---|---:|---:|---|
| Panjang robot | $0{,}45$ m | Tidak tersedia sebagai satu skalar audit | Dimensi nominal Bab 3; model menggunakan geometri tiap link |
| Lebar robot | $0{,}24$ m | Tidak tersedia sebagai satu skalar audit | Dimensi nominal Bab 3; tidak menggantikan geometri collision |
| Tinggi robot | $0{,}13$ m | Tidak tersedia sebagai satu skalar audit | Dimensi nominal Bab 3 |
| Jarak sumbu roda (*wheelbase*) | $0{,}27$ m | $0{,}269991$ m | Rekonstruksi URDF |
| Lebar tapak roda depan (*front track width*) | Tidak dicantumkan | $0{,}213921$ m | Rekonstruksi URDF |
| Lebar tapak roda belakang (*rear track width*) | Tidak dicantumkan | $0{,}203849$ m | Rekonstruksi URDF |
| Jari-jari roda | Tidak dicantumkan | $0{,}0340$ m | Geometri silinder collision roda |
| Lebar roda | Tidak dicantumkan | $0{,}0264$ m | Panjang silinder collision roda |
| Jarak antar titik pivot kemudi | Tidak dicantumkan | $0{,}179422$ m | Parameter geometri *kingpin* |
| Massa total model URDF | Tidak dicantumkan | $1{,}751233$ kg | Jumlah massa seluruh link |
| Batas sudut joint kemudi | Tidak dicantumkan | $\pm30^\circ$ | Batas joint pada URDF dan simulator |
| Batas sudut kemudi virtual | Tidak dicantumkan | $\pm26{,}6864^\circ$ | Batas masukan virtual sebelum pemetaan |
| Sudut acuan geometri CAD | Tidak dicantumkan | $30{,}0134^\circ$ / $23{,}2425^\circ$ | Acuan roda dalam / roda luar; bukan batas joint |

Model URDF memiliki 7 link dan 6 joint: satu `base_link`, dua *front knuckle*, empat link roda, dua *steering joint*, dan empat *wheel joint*. Sumbu joint kemudi berada pada arah $Z$ lokal, sedangkan sumbu rotasi roda berada pada arah $Y$ lokal roda. Setiap link memiliki definisi visual, collision, massa, dan inersia. Geometri visual digunakan untuk tampilan, sedangkan geometri collision digunakan dalam perhitungan kontak dan deteksi tabrakan. Mekanisme rack, gear, *compliance*, dan *backlash* tidak direpresentasikan sebagai mekanisme bergerak terpisah.

**Tabel 4.2. Struktur link dan joint model URDF**
`\label{tab:struktur_urdf}`

| Komponen | Jumlah | Rincian |
|---|---:|---|
| Link | 7 | `base_link`, dua *front knuckle*, dan empat roda |
| Joint | 6 | Dua *steering joint* dan empat *wheel joint* |
| Joint kemudi | 2 | `front_left_steering_joint`, `front_right_steering_joint` |
| Joint roda | 4 | Dua roda depan dan dua roda belakang |
| Sumbu joint kemudi | — | Arah $Z$ lokal |
| Sumbu joint roda | — | Arah $Y$ lokal roda |

Sistem koordinat perlu dibedakan antara kerangka arena dan kerangka robot. Kerangka global arena, $(X_W,Y_W,Z_W)$, memiliki $X_W$ ke arah depan arena, $Y_W$ ke arah kiri arena, dan $Z_W$ ke arah atas. Kerangka lokal robot, $(X_R,Y_R,Z_R)$, berpusat pada titik acuan robot dengan $X_R$ mengarah ke depan robot, $Y_R$ ke kiri robot, dan $Z_R$ ke atas robot. Titik acuan tersebut adalah titik tengah gandar belakang, bukan pusat massa.

Simulator memperoleh pose benda tegar pada kerangka inersial dan melakukan rekonstruksi pose titik tengah gandar belakang melalui transformasi posisi dan orientasi link dasar. Kecepatan linear pada titik acuan dikoreksi dari kecepatan pusat massa menggunakan kecepatan sudut dan vektor offset. Dengan cara ini, pose yang masuk ke pengendali konsisten dengan model kinematik, sedangkan pusat massa tetap digunakan untuk perhitungan dinamika benda tegar.

> **Placeholder Gambar 4.1.** Representasi model CLMR berbasis URDF pada lingkungan simulasi. `\label{fig:model_clmr_urdf}`. Sumber: URDF `clmr.urdf` dan mesh model; tangkapan layar baru belum dibuat.

> **Placeholder Gambar 4.2.** Kerangka koordinat global arena, kerangka lokal robot, dan titik tengah gandar belakang sebagai titik acuan. `\label{fig:frame_rear_axle}`. Sumber: definisi kerangka pada Bab 3 dan rekonstruksi pose pada antarmuka simulasi; gambar baru belum dibuat.

Konversi kemudi dimulai dari sudut kemudi virtual sepeda, $\delta_v$. Implementasi tidak mengganti pemetaan geometri hasil pengukuran dengan persamaan Ackermann ideal. Pemetaan menggunakan jarak *kingpin* dan dua sudut acuan geometri CAD, kemudian mencari nilai kemudi virtual yang menghasilkan kelengkungan yang dapat dicapai. Proses pencarian menggunakan inversi numerik, lalu sudut roda dibatasi oleh batas joint URDF sebesar $\pm30^\circ$. Pada belokan, sudut roda bagian dalam lebih besar daripada sudut roda bagian luar. Kecepatan roda belakang dihitung dari kecepatan longitudinal dan kelengkungan yang dihasilkan oleh sudut roda tersebut. Sudut virtual, sudut roda dalam dan luar, serta sudut joint aktual merupakan besaran yang berbeda. Pemetaan dan batas tersebut digunakan secara identik untuk DLM dan BSC.

#### Konfigurasi Lingkungan Simulasi

Lingkungan simulasi dibangun menggunakan PyBullet dengan arena dan robot dalam format URDF. PyBullet menyediakan representasi benda tegar, joint, aktuasi, kontak, gesekan, dan integrasi numerik. Arena dimuat sebagai benda tetap, sehingga perubahan keadaan yang diamati berasal dari gerak robot dan interaksinya dengan geometri arena.

Audit terhadap URDF arena memberikan batas lantai $x\in[0,2{,}5]$ m dan $y\in[0,1{,}5]$ m. Wilayah parkir memiliki batas $x\in[1{,}05,1{,}45]$ m dan $y\in[0{,}85,1{,}45]$ m. Geometri collision fisik terdiri atas obstacle kiri dengan batas $[0{,}65,1{,}05]\times[0{,}85,1{,}45]$ m, obstacle kanan dengan batas $[1{,}45,1{,}85]\times[0{,}85,1{,}45]$ m, dan dinding belakang dengan batas $[0{,}65,1{,}85]\times[1{,}45,1{,}50]$ m. Bukaan di bawah $y=0{,}85$ m merupakan pintu masuk parkir dan bukan obstacle. Marking visual tidak otomatis dianggap sebagai geometri collision. Pada evaluasi geometris, wilayah planar untuk pengukuran containment dan clearance juga dipisahkan dari geometri collision fisik; wilayah planar tersebut bukan bukti tambahan bahwa simulator mencatat tabrakan.

Target bantu berada pada pose $(1{,}25,0{,}95,\pi/2)$ dan target akhir pada pose $(1{,}25,1{,}10,\pi/2)$. Target tersebut dicantumkan untuk menjelaskan koordinat lingkungan dan antarmuka simulasi. Pembahasan strategi perpindahan target dan perbandingan kinerja ditempatkan pada subbagian berikut.

> **Placeholder Gambar 4.3.** Arena simulasi, batas lantai, wilayah parkir, obstacle fisik, dan bukaan masuk parkir. `\label{fig:arena_simulasi}`. Sumber: `arena_geometry_audit.json` yang direkonstruksi dari URDF arena; gambar baru belum dibuat.

**Tabel 4.3. Parameter lingkungan dan integrasi numerik**
`\label{tab:parameter_numerik_simulasi}`

| Parameter | Nilai | Keterangan |
|---|---:|---|
| Gravitasi | $-9{,}81$ m/s$^2$ | Arah $Z_W$ negatif |
| Langkah waktu fisika | $1/240$ s | Integrasi 240 Hz |
| Periode pembaruan pengendali | $0{,}1$ s | Pembaruan 10 Hz |
| Langkah fisika per pembaruan | 24 | $0{,}1/(1/240)$ |
| Iterasi solver | 100 | Parameter solver PyBullet |
| Gesekan lateral default | 1,0 | Parameter simulasi, bukan hasil kalibrasi |
| Kecepatan longitudinal maksimum | $0{,}25$ m/s | Saturasi perintah |
| Batas torsi pengendali posisi joint kemudi | $2{,}0$ N m | Parameter `force` untuk joint rotasi |
| Kecepatan sudut aktuator kemudi maksimum | $2{,}0$ rad/s | Parameter position control |
| Batas torsi perintah roda belakang | $1{,}0$ N m | Parameter `force` pada velocity control; bukan torsi terukur |
| Batas usaha joint kemudi pada URDF | $1{,}0$ N m | Atribut `effort` deklaratif URDF |
| Tinggi penempatan awal robot | $0{,}08$ m | Nilai inisialisasi model |
| Penyelarasan awal | $1{,}0$ s | Kemudi netral dan roda belakang tidak digerakkan |

Nilai `force` untuk joint rotasi dinyatakan sebagai batas torsi kendali dalam satuan N m agar berbeda dari kecepatan sudut dan sudut posisi. Nilai tersebut merupakan parameter numerik simulator, bukan hasil pengukuran torsi aktuator robot. Dalam satu interval pengendali, simulator menjalankan 24 langkah fisika sebelum keadaan robot dibaca dan dicatat. Penggunaan frekuensi integrasi yang lebih tinggi daripada frekuensi pembaruan pengendali membantu memisahkan integrasi benda tegar dari pembaruan hukum kontrol.

Pada setiap interval, keadaan robot dibaca pada titik tengah gandar belakang, kesalahan pose terhadap target aktif dihitung, dan pengendali menghasilkan kecepatan longitudinal serta kemudi virtual. Kemudi virtual dipetakan menjadi sudut roda kiri dan kanan, kecepatan roda belakang dihitung, kemudian perintah aktuator diterapkan. Setelah langkah fisika selesai, keadaan aktual, perintah, saturasi, dan informasi kontak dicatat. DLM dan BSC menggunakan model simulasi, antarmuka keadaan, pemetaan aktuator, dan format evaluasi yang sama.

State feedback diperoleh langsung dari keadaan benda tegar yang tersedia di PyBullet. Hal ini berbeda dari sistem lokalisasi fisik yang direncanakan menggunakan kamera dan marker ArUco. Hasil simulasi tidak menguji kesalahan deteksi kamera, kalibrasi kamera, ketidakpastian lokalisasi, atau kehilangan marker pada sistem fisik. Pada naskah final, uraian mengenai PyBullet perlu dilengkapi rujukan platform; kunci bibliografi yang terverifikasi belum ditemukan pada berkas bibliografi proyek yang diaudit.

#### Validasi Model Simulasi

Validasi model dikelompokkan menjadi verifikasi geometris-struktural, validasi statis, uji dinamik dasar, dan verifikasi integrasi. Kategori tersebut menilai konsistensi model dan antarmuka simulasi untuk evaluasi komparatif. Kategori tersebut tidak membuktikan bahwa model mereproduksi seluruh perilaku robot fisik.

**Tabel 4.4. Hasil verifikasi geometris dan struktural**
`\label{tab:verifikasi_geometri}`

| Pemeriksaan | Hasil terukur atau kriteria | Status | Makna |
|---|---|---|---|
| Hirarki, root, dan konektivitas URDF | Seluruh pemeriksaan laporan URDF lulus | Lulus | Struktur model konsisten |
| Jumlah link dan joint | 7 link dan 6 joint | Lulus | Sesuai URDF yang digunakan |
| Residual translasi transformasi visual | $5{,}46\times10^{-13}$ m | Lulus | Residual posisi, bukan galat manufaktur |
| Residual rotasi transformasi visual | $5{,}10\times10^{-12}$ rad | Lulus | Residual sudut, bukan galat orientasi fisik |
| Sumbu dan batas joint | Joint kemudi pada $Z$, roda pada $Y$, kemudi $\pm30^\circ$ | Lulus | Konfigurasi joint sesuai URDF |
| Massa dan inersia | Seluruh elemen terdefinisi pada URDF | Lulus | Konsistensi data model, bukan kalibrasi massa |

Residual translasi dinyatakan dalam meter dan residual rotasi dalam radian. Keduanya adalah selisih numerik antara transformasi yang direkonstruksi dan transformasi rujukan pada pemeriksaan URDF; keduanya tidak dapat ditafsirkan sebagai ketelitian manufaktur.

**Tabel 4.5. Hasil validasi statis dan dinamik dasar**
`\label{tab:validasi_statis_dinamis}`

| Kelompok uji | Pengukuran atau kriteria yang tersedia | Hasil |
|---|---|---|
| Rentang kemudi statis | 122 konfigurasi, interval $0{,}5^\circ$ | Tidak ada penetrasi tak terduga |
| Jarak minimum komponen yang tidak dimaksudkan bersentuhan | $0{,}007928$ m | Lulus audit statis |
| Kondisi diam | Kecepatan linear $1{,}04\times10^{-5}$ m/s; kecepatan sudut $6{,}77\times10^{-7}$ rad/s | Lulus; tidak ada tabrakan tak terduga |
| Gerak lurus pada $0{,}10$ m/s | Jarak $0{,}3077$ m selama 3 s; galat kecepatan $0{,}00251$ m/s | Lulus uji terbuka |
| Gerak lurus pada $0{,}25$ m/s | Jarak $0{,}7666$ m; galat kecepatan $0{,}00346$ m/s | Lulus uji terbuka |
| Gerak mundur, kemudi, dan penghentian | Tidak ada tabrakan tak terduga pada laporan uji | Lulus uji dasar |
| Batas kemiringan pada uji diam | Roll dan pitch masing-masing dilaporkan di bawah $0{,}2$ rad | Lulus kriteria uji laporan |

Uji dinamik tersebut merupakan uji respons model benda tegar dan antarmuka aktuator pada kasus terbuka. Laporan historis menyatakan bahwa DLM dan BSC belum diintegrasikan dalam uji dinamik tersebut. Oleh sebab itu, hasilnya tidak ditulis sebagai validasi closed-loop final dan tidak diperlakukan sebagai validasi terhadap robot fisik. Laporan tersebut disusun sebelum seluruh artefak konfigurasi final dikemas; kesesuaiannya dengan konfigurasi yang ditetapkan kemudian diverifikasi pada aspek URDF dan parameter dasar, tetapi angka uji dinamik historis tetap dipertahankan sebagai bukti uji antarmuka dengan kualifikasi tersebut.

> **Placeholder Gambar 4.4.** Respons model pada uji gerak lurus, kemudi, dan penghentian. `\label{fig:validasi_dinamik_model}`. Sumber: `pybullet_dynamic_validation_report.json`; log historis tersedia, tetapi tangkapan layar baru tidak dibuat.

Verifikasi integrasi memastikan bahwa ekstraksi pose menggunakan titik tengah gandar belakang, koreksi kecepatan terhadap offset pusat massa, pemetaan kemudi virtual ke joint kemudi, dan penerapan kecepatan roda belakang berjalan sesuai konfigurasi. Periode kontrol, jumlah langkah fisika, logging, dan evaluasi juga diperiksa. Kesamaan antarmuka ini penting agar perbedaan hasil DLM dan BSC tidak berasal dari model simulasi atau prosedur evaluasi yang berbeda.

Model simulasi tetap memiliki batasan. Koefisien gesekan dan parameter aktuator belum dikalibrasi melalui pengukuran robot. Representasi kemudi dan drivetrain menyederhanakan mekanisme mekanik; rack, *backlash*, *compliance*, dan gaya kontak internal tidak dimodelkan sebagai mekanisme terpisah. *State feedback* berasal dari simulator, sehingga gangguan sensor dan kegagalan lokalisasi fisik tidak tercakup. Dengan demikian, model dinyatakan konsisten dan layak untuk evaluasi komparatif berbasis simulasi pada asumsi yang telah ditetapkan, tetapi belum dapat dinyatakan tervalidasi terhadap robot fisik.
### 4.2.2 Penentuan Parameter Kontrol
#### Penalaan Parameter DLM

Hukum kontrol DLM menggunakan tiga penguatan. Penguatan radial $k_\rho$ menentukan respons terhadap jarak $\rho$ dan masuk ke perintah kecepatan longitudinal. Penguatan $k_\alpha$ mengatur respons terhadap galat arah pandang target, sedangkan $k_\beta$ mengatur kontribusi galat orientasi melalui kombinasi $\alpha-k_\beta\beta$. Hukum kontrol yang digunakan adalah

\begin{equation}
v=k_\rho\rho\cos\alpha,
\qquad
\omega=k_\alpha\alpha+k_\rho\operatorname{sinc}(\alpha)\cos\alpha(\alpha-k_\beta\beta).
\label{eq:dlm_hasil_simulasi}
\end{equation}

Definisi $\rho$, $\alpha$, dan $\beta$ mengikuti Bab 3, dengan pembungkusan sudut ke interval $[-\pi,\pi]$. Fungsi $\operatorname{sinc}(\alpha)=\sin\alpha/\alpha$ dievaluasi dengan limit satu di sekitar $\alpha=0$. Setelah itu $v$ dibatasi oleh kecepatan maksimum dan $\omega$ dipetakan ke sudut kemudi virtual. Syarat gain positif dan kestabilan model ideal tidak otomatis menentukan respons terbaik pada CLMR yang memiliki batas kecepatan, batas kemudi, kendala nonholonomik, dan perpindahan target.

Pencarian numerik dilakukan dari coarse ke fine. Ruang Cartesian coarse memiliki $7\times7\times9=441$ kombinasi, dengan $k_\rho\in[0{,}30,0{,}90]$ berlangkah $0{,}10$, $k_\alpha\in[0{,}70,2{,}50]$ berlangkah $0{,}30$, dan $k_\beta\in[1{,}00,5{,}00]$ berlangkah $0{,}50$. Manifest tahap tersebut juga memasukkan satu kandidat historis sebagai referensi baseline, yaitu $(k_\rho,k_\alpha,k_\beta)=(0{,}615,1{,}350,2{,}900)$, yang berada di luar grid Cartesian. Karena itu, jumlah kandidat yang tercatat adalah 442, bukan 441; kandidat baseline tidak boleh ditafsirkan sebagai titik tambahan yang dihasilkan oleh grid. Tahap boundary menggunakan $k_\rho\in[0{,}15,0{,}30]$, $k_\alpha\in[1{,}60,3{,}10]$, dan $k_\beta\in[3{,}00,6{,}00]$, dengan langkah masing-masing 0,05; 0,30; dan 0,50. Tahap fine menggunakan $k_\rho\in[0{,}250,0{,}350]$, $k_\alpha\in[2{,}200,3{,}400]$, dan $k_\beta\in[5{,}000,7{,}000]$, dengan langkah 0,025; 0,300; dan 0,500. Kandidat yang identik berdasarkan nilai gain tidak dihitung ulang sebagai kandidat baru.

**Tabel 4.6. Ruang pencarian dan tahapan penyaringan gain DLM**
`\label{tab:ruang_pencarian_dlm}`

| Tahap | Ruang atau aturan | Kandidat | Skenario | Hasil |
|---|---|---:|---:|---|
| Coarse grid | 0,30–0,90; 0,70–2,50; 1,00–5,00; langkah 0,10/0,30/0,50 | 442 dievaluasi; 0 digunakan kembali; 442 baru; kumulatif 442 | 6 | 2.652 simulasi baru; 2.652 catatan kandidat-skenario |
| Boundary refinement | 0,15–0,30; 1,60–3,10; 3,00–6,00 | 168 dievaluasi; 20 digunakan kembali; 148 baru; kumulatif 590 | 6 | 120 catatan-skenario digunakan kembali; 888 simulasi baru; 1.008 catatan kandidat-skenario |
| Fine grid | 0,250–0,350; 2,200–3,400; 5,000–7,000; langkah 0,025/0,300/0,500 | 125 dievaluasi; 24 digunakan kembali; 101 baru; kumulatif 691 | 6 | 144 catatan-skenario digunakan kembali; 606 simulasi baru; 750 catatan kandidat-skenario |
| Extended validation | 52 kandidat shortlist hasil deduplikasi | 52 kandidat digunakan kembali; tidak ada kandidat gain baru; kumulatif 691 | 12 | 312 catatan-skenario historis digunakan kembali; 312 simulasi untuk enam skenario tambahan; 624 catatan kandidat-skenario; 51 kandidat mencapai 8/12 dan 1 kandidat mencapai 6/12 |

Angka tersebut membedakan kandidat, catatan evaluasi kandidat-skenario, dan simulasi baru. Tahap extended menambahkan offset nominal $10^\circ$, $15^\circ$, dan $45^\circ$ pada sisi kiri dan kanan. Penyaring gain positif adalah penyaring ruang pencarian, bukan bukti kestabilan sistem terbatas.

Kandidat dirangking secara leksikografis dengan urutan: integrasi valid, jumlah tabrakan tak terduga, jumlah keberhasilan parkir secara menurun, galat pose ternormalisasi, saturasi kemudi, deviasi lateral maksimum, percepatan longitudinal, percepatan sudut, jerk, rasio lintasan, lalu identitas kandidat. Jadi, metode ini bukan optimasi multiobjektif berbobot. Nama field historis pada evaluator dipertahankan hanya untuk traceability dan tidak mengubah interpretasi metrik sebagai deviasi geometris.

\begin{equation}
J_{\mathrm{pose}}=\frac{1}{n}\sum_{i=1}^{n}\left(\frac{e_{p,i}}{\varepsilon_{p,\mathrm{tuning}}}+\frac{|e_{\theta,i}|}{\varepsilon_{\theta,\mathrm{tuning}}}\right),
\qquad \varepsilon_{p,\mathrm{tuning}}=0{,}01\ \mathrm{m},\quad \varepsilon_{\theta,\mathrm{tuning}}=5^\circ.
\label{eq:jpose_dlm}
\end{equation}

Normalisasi historis ini berbeda dari toleransi penerimaan tesis sebesar $0{,}10$ m. Kegagalan parkir tetap dipertahankan sebagai hasil kandidat dan memengaruhi jumlah keberhasilan. Catatan dengan integrasi tidak valid, metrik tidak lengkap, atau nilai nonhingga tidak dapat dipromosikan sebagai kandidat valid.

**Tabel 4.7. Ringkasan hasil pencarian gain DLM**
`\label{tab:hasil_pencarian_dlm}`

| Tahap | Kandidat menonjol | Keberhasilan terbaik | Objektif atau temuan | Keputusan |
|---|---|---:|---|---|
| Coarse grid | Kandidat terbaik tahap awal | 4/6 | Tidak ada kandidat 5/6 atau 6/6 | Refinement |
| Boundary refinement | $(0{,}300,2{,}800,6{,}000)$ | 4/6 | Wilayah gain lebih tinggi | Fine grid |
| Fine grid | $(0{,}275,2{,}500,5{,}500)$ | 4/6 | Terbaik pada grid fine | Shortlist |
| Extended validation | $(0{,}350,3{,}400,6{,}500)$ | 8/12 | $J_{\mathrm{pose}}=3{,}633918$; integrasi valid; tabrakan nol | Dipilih untuk validasi lanjutan |

Hasil ini menunjukkan kandidat terbaik dalam ruang dan kriteria yang diuji, bukan optimum global. Angka pencarian gain juga bukan tingkat keberhasilan Monte Carlo final karena distribusi kondisi awal, jumlah skenario, toleransi, dan prosedur evaluasinya berbeda. Gain DLM akhir adalah $k_\rho=0{,}350$, $k_\alpha=3{,}400$, dan $k_\beta=6{,}500$. Pemilihan gain, waypoint, dan kebijakan penghentian merupakan keputusan yang terpisah.

> **Placeholder Gambar 4.5.** Alur pencarian gain DLM dari coarse grid hingga validasi lanjutan. `\label{fig:alur_pencarian_gain}`. Sumber: artefak pembangkitan kandidat, manifest, dan laporan pencarian gain historis; diagram baru belum dibuat.
#### Penentuan Parameter BSC dengan *Pole Matching*

##### Tujuan dan rekonsiliasi notasi

Parameter BSC ditentukan setelah gain DLM dipilih agar dinamika galat lokal memiliki pole yang sama pada model ideal tanpa saturasi. Tujuan ini tidak menyamakan lintasan nonlinear, perintah aktuator, respons gangguan, atau konvergensi global.

Dengan definisi polar pada Bab 3, variabel galat bantu BSC adalah

\begin{equation}
z=\alpha-k_{\beta,B}\beta.
\label{eq:bsc_z_hasil}
\end{equation}

Subskrip $B$ membedakan gain BSC dari gain DLM. Hukum BSC yang direkonsiliasi dengan implementasi adalah

\begin{equation}
\omega=(1+k_{\beta,B})k_{\rho,B}\sin\alpha\cos\alpha+k_z z-k_{\rho,B}g(\alpha)\beta,
\qquad g(\alpha)=\frac{\sin\alpha\cos\alpha}{\alpha},\quad g(0)=1.
\label{eq:bsc_hasil_simulasi}
\end{equation}

Audit matematis menghasilkan residual keluaran unsaturated maksimum nol pada tiga probe. Implementasi tetap menggunakan saturasi kecepatan dan kemudi serta pengaman penyebut pada konversi kemudi, sehingga kesetaraan berikut berlaku pada hukum ideal lokal sebelum pembatasan.

##### Linearisasi lokal dan pencocokan koefisien

Linearisasi lokal hanya digunakan pada daerah pendekatan dengan $\rho>0$, galat sudut kecil, dan hukum kinematik ideal tanpa saturasi. Persamaan polar mengandung suku $v/\rho$, sehingga koordinat polar singular pada $\rho=0$. Dengan $\sin\alpha\approx\alpha$, $\cos\alpha\approx1$, dan $\operatorname{sinc}(\alpha)\approx1$, linearisasi DLM di sekitar target menghasilkan

\begin{equation}
\begin{bmatrix}\dot{\alpha}\\\dot{\beta}\end{bmatrix}=
\begin{bmatrix}-k_{\alpha,D}&k_{\rho,D}k_{\beta,D}\\-k_{\rho,D}&0\end{bmatrix}
\begin{bmatrix}\alpha\\\beta\end{bmatrix},
\qquad P_{\mathrm{DLM}}(s)=s^2+k_{\alpha,D}s+k_{\rho,D}^2k_{\beta,D}.
\label{eq:dlm_linear_pole}
\end{equation}

Pole radialnya adalah $s_\rho=-k_{\rho,D}$. Dari dinamika galat yang direkonsiliasi, $\dot\beta=-k_{\rho,B}g(\alpha)(z+k_{\beta,B}\beta)$ dan $\dot z=-k_z z+k_{\rho,B}g(\alpha)\beta$. Pada daerah lokal $g(\alpha)\approx1$, sehingga dengan keadaan $[\beta,z]^T$ diperoleh

\begin{equation}
\begin{bmatrix}\dot{\beta}\\\dot{z}\end{bmatrix}=
\begin{bmatrix}-k_{\rho,B}k_{\beta,B}&-k_{\rho,B}\\k_{\rho,B}&-k_z\end{bmatrix}
\begin{bmatrix}\beta\\z\end{bmatrix},
\qquad P_{\mathrm{BSC}}(s)=s^2+(k_{\rho,B}k_{\beta,B}+k_z)s+k_{\rho,B}(k_zk_{\beta,B}+k_{\rho,B}).
\label{eq:bsc_linear_pole}
\end{equation}

Matriks tersebut konsisten dengan urutan keadaan yang dinyatakan; bentuk dengan elemen diagonal tertukar tidak konsisten dengan urutan $[\beta,z]^T$. Polinom karakteristiknya tetap sama karena jejak dan determinannya menghasilkan koefisien yang sama. Pencocokan radial menetapkan $k_{\rho,B}=k_{\rho,D}$. Dengan menyamakan koefisien diperoleh

\begin{align}
k_{\rho,B}k_{\beta,B}+k_z&=k_{\alpha,D},\\
k_{\rho,B}(k_zk_{\beta,B}+k_{\rho,B})&=k_{\rho,D}^{2}k_{\beta,D}.
\label{eq:kondisi_pole_matching}
\end{align}

Substitusi $k_z=k_{\alpha,D}-k_{\rho,B}k_{\beta,B}$ menghasilkan

\begin{equation}
k_{\rho,B}k_{\beta,B}^{2}-k_{\alpha,D}k_{\beta,B}+\left(\frac{k_{\rho,D}^{2}k_{\beta,D}}{k_{\rho,B}}-k_{\rho,B}\right)=0.
\label{eq:kuadrat_bsc}
\end{equation}

Untuk gain DLM akhir, persamaannya adalah $0{,}350k_{\beta,B}^{2}-3{,}400k_{\beta,B}+1{,}925=0$.

**Tabel 4.8. Solusi positif *pole matching* BSC**
`\label{tab:solusi_pole_matching}`

| Solusi | $k_{\rho,B}$ | $k_{\beta,B}$ | $k_z$ | Koefisien $s$ | Koefisien konstanta | Residual |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0,350000000 | 9,110592837 | 0,211292507 | 3,400000000 | 0,796250000 | $2{,}22\times10^{-16}$ |
| 2 | 0,350000000 | 0,603692877 | 3,188707493 | 3,400000000 | 0,796250000 | $2{,}22\times10^{-16}$ |

Kedua solusi memenuhi persamaan pencocokan. Audit kandidat menunjukkan integrasi valid, nol tabrakan tak terduga, dan 4/6 keberhasilan pada kedua solusi. Solusi 2 memiliki rata-rata $J_{\mathrm{pose}}=1{,}511039330$, lebih rendah daripada solusi 1 sebesar $1{,}724270488$. Solusi 1 memiliki saturasi kemudi rata-rata $39{,}2854\%$, sedikit lebih rendah daripada solusi 2 sebesar $40{,}2852\%$. Karena galat pose muncul lebih dahulu pada ranking, solusi 2 dipilih. Keputusan ini adalah tie-breaking praktis, bukan klaim optimalitas global.

Gain BSC akhir adalah

\begin{equation}
k_{\rho,B}=0{,}350,
\qquad k_{\beta,B}=0{,}6036928768687413,
\qquad k_z=3{,}1887074930959405.
\label{eq:gain_bsc_final}
\end{equation}

Kedua pengendali memiliki polinom lokal $P(s)=s^2+3{,}4s+0{,}79625$ dengan pole sudut $s_1=-3{,}146979613$ dan $s_2=-0{,}253020387$, serta pole radial $s_\rho=-0{,}350$. Frekuensi naturalnya $\omega_n=0{,}892328415$ rad/s dan rasio redamannya $\zeta=1{,}905128170$. Interpretasi overdamped berlaku hanya pada model sudut linear orde dua; hal tersebut tidak meniadakan osilasi pada lintasan nonlinear terbatas. Dengan demikian, pencocokan polinom berarti pencocokan eigenvalue lokal, bukan kesamaan matriks keadaan, koordinat keadaan, respons transien, atau perintah aktuator.

> **Placeholder Gambar 4.6.** Perbandingan lokasi pole lokal DLM dan BSC pada bidang kompleks. `\label{fig:pole_matching_dlm_bsc}`. Sumber: `pole_comparison.csv` dan `pole_locations.png`; gambar historis tersedia.

##### Batas interpretasi *pole matching*

*Pole matching* menghasilkan eigenvalue yang sama pada model galat linear lokal kedua pengendali berdasarkan asumsi model ideal tanpa saturasi. Hal tersebut tidak menyamakan matriks keadaan, koordinat keadaan, respons transien, dinamika nonlinear, perintah aktuator, atau perilaku konvergensi global. DLM dan BSC tetap berbeda pada struktur nonlinear, variabel bantu, pemetaan aktuator, kendala nonholonomik, dan perpindahan waypoint. BSC juga tidak dioptimasi nonlinear secara independen setelah pencocokan, sehingga pemilihan solusi berpotensi dipengaruhi oleh gain DLM yang telah ditetapkan.

### 4.2.3 Validasi Strategi Parkir Otomatis

Setelah parameter pengendali ditetapkan, strategi parkir diuji sebagai gabungan antara penempatan dua titik target, aturan perpindahan target, dan kebijakan penghentian. Ketiga komponen tersebut dipisahkan dari penalaan gain karena masing-masing memengaruhi aspek yang berbeda. Gain memengaruhi respons pengendali terhadap galat, titik target menentukan referensi pose antara, sedangkan kebijakan penghentian menentukan kapan perintah gerak dihentikan dan bagaimana penerimaan pose diamati. Validasi pada subbagian ini menggunakan konfigurasi akhir yang sama untuk pengujian nominal dan Monte Carlo.

#### Penentuan Titik Target Parkir

##### Strategi dua titik target

CLMR memiliki kendala nonholonomik dan batas sudut kemudi, sehingga pengendali tidak dapat mengatur posisi dan orientasi secara bebas seperti robot holonomik. Strategi parkir menggunakan satu target antara dan satu target akhir untuk menyediakan referensi pose secara bertahap. Target antara membantu robot mendekati area parkir dengan arah gerak yang lebih sesuai, sedangkan target akhir menentukan pose parkir yang dievaluasi. Strategi ini merupakan stabilisasi terhadap dua pose, bukan pelacakan lintasan berwaktu; tidak ada lintasan posisi yang harus dilalui pada setiap waktu.

Konfigurasi awal menggunakan Goal 1 pada $(1{,}25,0{,}75,\pi/2)$ dan Goal 2 pada $(1{,}25,1{,}10,\pi/2)$ dalam kerangka global arena. Konfigurasi tersebut digunakan pada penyaringan awal. Hasil pengujian menunjukkan bahwa penalaan gain DLM saja belum menghilangkan kegagalan pada offset orientasi besar. Kandidat DLM terbaik pada validasi diperluas mencapai 8 dari 12 keberhasilan, sedangkan beberapa kegagalan pada offset $45^\circ$ dan $60^\circ$ berkaitan dengan kombinasi saturasi kemudi, penurunan kecepatan longitudinal, dan galat orientasi akhir.

Secara kinematik, komponen kecepatan longitudinal DLM dirumuskan sebagai

\begin{equation}
v=k_\rho\rho\cos\alpha.
\label{eq:dlm_kecepatan_strategi}
\end{equation}

Ketika $|\alpha|$ mendekati $\pi/2$, $\cos\alpha$ mendekati nol sehingga kecepatan perintah dapat mengecil walaupun jarak terhadap target masih tidak nol. Pada model sepeda, hubungan ideal antara kecepatan longitudinal dan kecepatan sudut adalah

\begin{equation}
\omega_{\mathrm{ideal}}=\frac{v}{L}\tan\delta_v,
\label{eq:hubungan_kinematik_strategi}
\end{equation}

dengan $L$ jarak sumbu roda dan $\delta_v$ sudut kemudi virtual. Pada CLMR terbatas, sudut kemudi aktual dibatasi dan dipetakan melalui geometri kemudi, sehingga $\omega_{\mathrm{actual}}$ dapat lebih kecil daripada nilai ideal. Oleh karena itu, kecepatan sudut yang dihitung pengendali, kecepatan sudut yang dapat dicapai setelah pemetaan aktuator, dan kecepatan sudut yang terukur dalam simulasi merupakan tiga besaran yang berbeda. Mekanisme ini mendukung interpretasi stagnasi pada sebagian kasus, tetapi tidak membuktikan bahwa semua kegagalan memiliki penyebab tunggal.

##### Evaluasi posisi target antara

Perubahan posisi Goal 1 dievaluasi setelah terlihat bahwa beberapa kegagalan tetap terjadi meskipun gain telah ditentukan. Penyaringan awal W0 pada $y_1=0{,}55$ sampai $0{,}80$ m tidak menghasilkan keberhasilan pada dua kasus offset besar yang diuji. Evaluasi lanjutan membandingkan beberapa posisi target antara dengan Goal 2 tetap. Perbandingan yang relevan antara W075 dan W095 diringkas pada Tabel 4.9.

**Tabel 4.9. Perbandingan konfigurasi target antara pada evaluasi strategi**
`\label{tab:perbandingan_waypoint_strategi}`

| Konfigurasi | Goal 1 $(x_1,y_1,\theta_1)$ | Goal 2 | Keberhasilan historis | $J_{\mathrm{pose}}$ rata-rata | Integrasi/tabrakan |
|---|---|---|---:|---:|---|
| W075 | $(1{,}25,0{,}75,\pi/2)$ | $(1{,}25,1{,}10,\pi/2)$ | 8/12 | 3,633918 | Valid; 0 tabrakan tak terduga |
| W095 | $(1{,}25,0{,}95,\pi/2)$ | $(1{,}25,1{,}10,\pi/2)$ | 8/12 | 1,585540 | Valid; 0 tabrakan tak terduga |

W095 mempertahankan jumlah keberhasilan sebesar 8/12, tetapi menurunkan objektif galat pose dibandingkan W075. Penurunannya adalah

\begin{equation}
\frac{3{,}6339178678-1{,}5855404268}{3{,}6339178678}\times100\%=56{,}3683\%\approx56{,}37\%.
\label{eq:reduksi_objektif_waypoint}
\end{equation}

Karena itu, W095 dipilih sebagai target antara akhir. Hasil tersebut tidak menunjukkan bahwa perubahan waypoint saja menghasilkan keberhasilan sempurna. Pemilihannya terutama didasarkan pada evaluasi DLM, sehingga masih terdapat potensi bias seleksi ketika konfigurasi yang sama digunakan untuk BSC. Selain itu, pemilihan titik target tidak membuktikan clearance geometris sepanjang lintasan; aspek tersebut dievaluasi terpisah dari penerimaan pose.

#### Transisi Target dan Kriteria Penghentian

##### Mekanisme perpindahan target

Pada awal gerak, Goal 1 menjadi target aktif. Jarak terhadap Goal 1 dihitung dari posisi titik acuan gandar belakang. Perpindahan dilakukan jika

\begin{equation}
\rho_1<\varepsilon_{\mathrm{trans}},
\qquad \varepsilon_{\mathrm{trans}}=0{,}15\ \mathrm{m}.
\label{eq:transisi_goal_strategi}
\end{equation}

Operator yang digunakan adalah pertidaksamaan ketat. Setelah kondisi terpenuhi, indeks target berubah dari Goal 1 ke Goal 2 dan galat polar dihitung ulang terhadap Goal 2. Tidak ada syarat orientasi tambahan pada transisi, robot tidak dihentikan saat perpindahan, dan transisi balik tidak diizinkan. Dengan demikian, robot tidak harus mencapai pose orientasi Goal 1 secara tepat sebelum berpindah. Nilai radius transisi kebetulan sama dengan jarak $0{,}15$ m antara koordinat $y$ kedua target, tetapi keduanya memiliki makna berbeda: yang pertama adalah ambang keputusan, sedangkan yang kedua adalah konfigurasi geometris target.

##### Kriteria penghentian awal dan penerimaan tesis

Kriteria presisi historis menggunakan galat posisi $0{,}01$ m dan galat orientasi $5^\circ$, dengan batas waktu manuver aktif 30 s. Kriteria ini lebih ketat pada posisi daripada kriteria penerimaan tesis, yaitu $0{,}10$ m dan $5^\circ$. Perbedaan tersebut harus dipertahankan dalam interpretasi: keberhasilan kriteria presisi, penerimaan pose tesis, waktu masuk pertama ke wilayah toleransi, dan waktu terminasi bukan besaran yang sama.

Analisis offline terhadap lintasan historis menunjukkan bahwa masuk sementara ke wilayah penerimaan tidak cukup untuk menyatakan penerimaan berkelanjutan. Pada beberapa kasus offset $45^\circ$ dan $60^\circ$, robot dapat memasuki toleransi posisi tetapi tetap memiliki galat orientasi yang lebih besar atau keluar kembali dari wilayah penerimaan. Karena itu, konfigurasi akhir menggunakan konfirmasi berkelanjutan sebelum penghentian.

##### Evaluasi strategi penghentian

Strategi yang dibandingkan didefinisikan dari implementasi dan skrip evaluasi, bukan dari nama atau durasinya saja. S0 adalah strategi presisi historis tanpa konfirmasi: pemicu langsung terjadi ketika galat posisi tidak melebihi $0{,}01$ m dan galat orientasi tidak melebihi $5^\circ$. S0 bukan penerimaan tesis instan tanpa konfirmasi. S1, S2, dan S3 menggunakan wilayah penerimaan tesis ($0{,}10$ m dan $5^\circ$) dengan konfirmasi berturut-turut selama 0,5 s, 1,0 s, dan 2,0 s. Semua strategi mensyaratkan Goal 2 sudah aktif dan mengatur ulang episode apabila salah satu toleransi dilanggar. Perbandingan menggunakan analisis offline lintasan historis dan dibedakan dari validasi dinamik historis maupun validasi nominal akhir.

**Tabel 4.10. Perbandingan strategi penghentian**
`\label{tab:perbandingan_strategi_penghentian}`

| Strategi | Konfirmasi | Pemicu yang memenuhi syarat | Presisi historis dipertahankan | Margin ternormalisasi minimum | Keputusan |
|---|---:|---:|---:|---:|---|
| S0 | 0 s | 18 | 18 | 0,000209 | Tidak dipilih |
| S1 | 0,5 s | 24 | 18 | 0,196667 | Kandidat pembanding |
| S2 | 1,0 s | 24 | 18 | 0,281708 | Dipilih |
| S3 | 2,0 s | 24 | 18 | 0,0148178 | Kandidat pembanding |

Pada Tabel 4.10, pemicu yang memenuhi syarat adalah jumlah catatan/controller-skenario yang memiliki episode penerimaan yang memenuhi aturan strategi. Presisi historis dipertahankan adalah jumlah catatan yang memenuhi aturan strategi dan juga memiliki hasil kriteria presisi $0{,}01$ m--$5^\circ$. Margin ternormalisasi pada catatan ke-$i$ didefinisikan sebagai

\begin{equation}
m_i=\min\left(\frac{e_{p,\mathrm{batas}}-e_{p,i}}{0{,}10\ \mathrm{m}},
\frac{e_{\theta,\mathrm{batas}}-e_{\theta,i}}{5^\circ}\right),
\label{eq:margin_strategi_penghentian}
\end{equation}

dengan $e_{p,\mathrm{batas}}=0{,}10$ m untuk S1--S3 dan $e_{p,\mathrm{batas}}=0{,}01$ m untuk S0, sedangkan $e_{\theta,\mathrm{batas}}=5^\circ$. Nilai pada tabel adalah $\min_i m_i$ atas catatan yang memenuhi syarat. Margin yang lebih besar menunjukkan bahwa pemicu terdekat masih memiliki sisa toleransi yang lebih besar terhadap batas penerimaan. S2 dipilih karena memenuhi seluruh pemicu pada dataset evaluasi, mempertahankan jumlah keberhasilan presisi historis yang sama dengan S1 dan S3, serta memiliki margin minimum terbesar dalam ranking terkoreksi. Sebagian evaluasi strategi penghentian mencatat 36 peluncuran aktual untuk 24 catatan unik karena terdapat pengulangan historis yang terdokumentasi; hal tersebut tidak diperlakukan sebagai 36 kondisi nominal yang berbeda.

##### Implementasi strategi akhir

Accounting tersebut harus dibaca sebagai beberapa lapisan bukti. Analisis offline lintasan historis tidak menambah peluncuran. Penyaringan strategi dinamik mencatat 36 peluncuran aktual untuk 24 catatan unik, termasuk pengulangan yang tidak mewakili kondisi awal baru. Batch validasi akhir pertama mencatat 24 peluncuran infrastruktur yang gagal sebelum menghasilkan lintasan dinamik akibat kesalahan serialisasi; catatan ini tidak diklasifikasikan sebagai kegagalan pengendali. Pemulihan berikutnya menghasilkan 24 catatan unik melalui 2 catatan pilot yang diimpor dan 22 peluncuran baru. Catatan tersebut kemudian dikemas sebagai baseline nominal akhir.

Secara formal, untuk sampel ke-$k$ pada fase Goal 2 digunakan

\begin{align}
e_p(k)&=\sqrt{(x_2-x_k)^2+(y_2-y_k)^2},\\
e_\theta(k)&=\left|\operatorname{wrap}_{(-\pi,\pi]}(\theta_2-\theta_k)\right|.
\end{align}

Kondisi penerimaan tesis adalah $A_k=[e_p(k)\leq0{,}10\ \mathrm{m}]\land[e_\theta(k)\leq5^\circ]$, sedangkan kondisi presisi adalah $P_k=[e_p(k)\leq0{,}01\ \mathrm{m}]\land[e_\theta(k)\leq5^\circ]$. Keduanya hanya dievaluasi setelah Goal 2 aktif. Jika $A_k$ benar, timestamp awal episode disimpan; konfirmasi berhasil ketika $t_k-t_{\mathrm{awal}}\geq1{,}0$ s tanpa pelanggaran. Jika $A_k$ salah, timestamp tersebut dihapus dan episode dimulai kembali pada sampel penerimaan berikutnya. Terminal latch kemudian memerintahkan kecepatan roda belakang nol, mempertahankan kemudi terakhir, dan menonaktifkan pengendali selama interval hold.

Pada konfigurasi akhir, Goal 2 harus aktif sebelum penghentian. Penghentian dipicu apabila kriteria presisi terpenuhi atau kondisi penerimaan tesis—galat posisi tidak lebih dari $0{,}10$ m dan galat orientasi tidak lebih dari $5^\circ$—telah dipenuhi secara berkelanjutan selama 1,0 s. Penghitung konfirmasi diatur ulang jika salah satu syarat dilanggar. Setelah pemicu terjadi, keadaan penghentian dikunci, kecepatan roda belakang diperintahkan nol, perintah kemudi terakhir dipertahankan, dan pengendali tidak diaktifkan kembali.

Robot tetap disimulasikan selama 2,0 s setelah pemicu. Dengan periode pengendali 0,1 s, interval ini diamati melalui 20 sampel hold pada catatan akhir. Interval hold merupakan observasi setelah pemicu dan tidak diperlakukan sebagai bagian dari anggaran manuver aktif 30 s. Pose dan kecepatan tetap diukur selama hold; perintah nol tidak berarti bahwa kecepatan terukur langsung menjadi nol. Karena itu, penerimaan akhir dan penerimaan berkelanjutan selama hold dilaporkan secara terpisah. Klasifikasi keadaan diam yang tersedia pada catatan akhir hanya menyatakan bahwa keadaan telah diukur, bukan bahwa ambang stasioner tervalidasi telah dipenuhi; oleh sebab itu, periode hold tidak digunakan untuk menyatakan kestabilan fisik asimtotik.

Secara diskrit, jika $A_k$ menyatakan kondisi penerimaan simultan pada pengamatan ke-$k$, maka konfirmasi dilakukan ketika seluruh sampel dalam episode tetap memenuhi $A_k=1$ dan $t_k-t_{\mathrm{awal}}\geq1{,}0$ s. Kondisi ini menjamin konsistensi pada sampel pengendali yang tercatat, bukan setiap saat kontinu di antara dua sampel. Durasi konfirmasi ini berbeda dari settling time, yang dihitung offline sebagai waktu pertama dengan pemenuhan berkelanjutan sampai akhir observasi. Jika batas waktu aktif 30 s tercapai tanpa pemicu yang sah, manuver diklasifikasikan sebagai timeout dan lintasan lengkap tetap dipertahankan; timeout tidak otomatis dianggap sebagai terminal hold yang berhasil.

Durasi konfirmasi dihitung dari timestamp aktual, bukan dari jumlah sampel secara langsung. Dengan demikian, durasi 1,0 s pada periode 0,1 s biasanya mencakup sampel pada awal episode dan sampel ketika selisih waktu telah mencapai 1,0 s. Durasi ini bukan settling-time metric; settling time mengevaluasi keberlanjutan penerimaan sampai akhir observasi. Interval hold 2,0 s dimulai setelah terminal latch dan tidak diperlakukan sebagai keberhasilan timeout.

#### Hasil Pengujian Kondisi Awal Nominal

##### Konfigurasi skenario nominal

Validasi nominal menggunakan enam offset orientasi, yaitu $0^\circ$, $10^\circ$, $15^\circ$, $30^\circ$, $45^\circ$, dan $60^\circ$, pada sisi kiri dan kanan. Posisi awal nominal sisi kiri adalah $(0{,}25,0{,}15)$ m, sedangkan sisi kanan adalah $(2{,}25,0{,}15)$ m. Orientasi awal mengikuti konvensi fisik robot pada kerangka arena; tanda orientasi sisi kanan tidak diganti menggunakan konvensi historis yang berbeda. Dengan demikian, terdapat 12 skenario untuk masing-masing pengendali dan 24 eksekusi pada validasi nominal akhir.

**Tabel 4.11. Kondisi awal nominal dan target aktif**
`\label{tab:kondisi_awal_nominal}`

| Skenario | Sisi | Posisi awal nominal (m) | Offset orientasi nominal | Heading global awal | Goal 1 | Goal 2 |
|---|---|---|---:|---|---|
| LEFT_0, LEFT_10, LEFT_15, LEFT_30, LEFT_45, LEFT_60 | Kiri | $(0{,}25,0{,}15)$ | $\varphi\in\{0^\circ,10^\circ,15^\circ,30^\circ,45^\circ,60^\circ\}$ | $\theta_0=\varphi$ | $(1{,}25,0{,}95,\pi/2)$ | $(1{,}25,1{,}10,\pi/2)$ |
| RIGHT_0, RIGHT_10, RIGHT_15, RIGHT_30, RIGHT_45, RIGHT_60 | Kanan | $(2{,}25,0{,}15)$ | $\varphi\in\{0^\circ,10^\circ,15^\circ,30^\circ,45^\circ,60^\circ\}$ | $\theta_0=180^\circ-\varphi$ | $(1{,}25,0{,}95,\pi/2)$ | $(1{,}25,1{,}10,\pi/2)$ |

Dengan demikian, heading global nominal sisi kiri berturut-turut adalah $0^\circ,10^\circ,15^\circ,30^\circ,45^\circ,60^\circ$, sedangkan sisi kanan adalah $180^\circ,170^\circ,165^\circ,150^\circ,135^\circ,120^\circ$. Representasi sudut yang ekuivalen setelah pembungkusan diperlakukan identik. Validasi nominal dilakukan sebelum Monte Carlo untuk memastikan bahwa kedua pengendali menerima plant, target, aturan transisi, batas aktuator, dan prosedur evaluasi yang sama. Dengan demikian, pengujian ini memeriksa kelayakan konfigurasi dasar, bukan robustness terhadap seluruh domain kondisi awal.

##### Hasil validasi nominal akhir

Pada catatan validasi akhir, seluruh 24 eksekusi memiliki integrasi valid, tidak memiliki tabrakan tak terduga, memiliki satu pemicu terminal, hold 2,0 s dengan 20 sampel, perintah roda belakang nol, dan pengendali tidak aktif kembali selama hold. DLM dan BSC masing-masing memperoleh penerimaan pose tesis 12/12 dan penerimaan berkelanjutan 12/12. Seluruh pemicu pada catatan akhir adalah konfirmasi penerimaan tesis; hal ini berbeda dari keberhasilan kriteria presisi historis yang lebih ketat.

**Tabel 4.12. Hasil nominal berdasarkan skenario**
`\label{tab:hasil_validasi_nominal}`

| Skenario | DLM $e_p$ (m) | DLM $e_\theta$ (deg) | BSC $e_p$ (m) | BSC $e_\theta$ (deg) | Pemicu | Hold |
|---|---:|---:|---:|---:|---|---|
| LEFT_0 | 0,067259 | 2,0366 | 0,067497 | 0,0491 | konfirmasi tesis | 2,0 s |
| RIGHT_0 | 0,067643 | 1,9522 | 0,067924 | 0,0365 | konfirmasi tesis | 2,0 s |
| LEFT_10 | 0,068333 | 2,9310 | 0,067159 | 0,1699 | konfirmasi tesis | 2,0 s |
| RIGHT_10 | 0,068715 | 2,9341 | 0,067148 | 0,1874 | konfirmasi tesis | 2,0 s |
| LEFT_15 | 0,067733 | 3,0464 | 0,066908 | 0,2688 | konfirmasi tesis | 2,0 s |
| RIGHT_15 | 0,068015 | 3,0635 | 0,067051 | 0,2647 | konfirmasi tesis | 2,0 s |
| LEFT_30 | 0,068209 | 3,2665 | 0,067076 | 1,1179 | konfirmasi tesis | 2,0 s |
| RIGHT_30 | 0,068447 | 3,2188 | 0,067316 | 1,1642 | konfirmasi tesis | 2,0 s |
| LEFT_45 | 0,067245 | 1,4337 | 0,068221 | 3,3255 | konfirmasi tesis | 2,0 s |
| RIGHT_45 | 0,067390 | 1,3873 | 0,068227 | 3,3296 | konfirmasi tesis | 2,0 s |
| LEFT_60 | 0,062830 | 2,0748 | 0,069825 | 0,6153 | konfirmasi tesis | 2,0 s |
| RIGHT_60 | 0,062738 | 2,0499 | 0,069660 | 0,6202 | konfirmasi tesis | 2,0 s |

Nilai pada Tabel 4.12 adalah galat pose akhir terhadap Goal 2 yang diukur dari titik tengah gandar belakang. Penerimaan pose tidak boleh dibaca sebagai bukti bahwa seluruh footprint robot berada di dalam slot atau bahwa tidak terjadi overlap geometris planar. Berdasarkan definisi deteksi tabrakan simulator, catatan nominal tidak menunjukkan tabrakan tak terduga; evaluasi containment dan clearance merupakan pertanyaan geometris yang berbeda.

##### Analisis lintasan dan kesimpulan validasi

Lintasan nominal memperlihatkan urutan gerak menuju Goal 1, perpindahan berbasis jarak menuju Goal 2, konfirmasi penerimaan, dan hold setelah penghentian. Perpindahan tercatat pada sekitar 7,2–7,4 s pada lintasan nominal, sedangkan pemicu terminal terjadi sekitar 11,2–11,9 s untuk DLM dan 11,3–11,5 s untuk BSC, bergantung pada skenario. Offset $45^\circ$ dan $60^\circ$ tetap menunjukkan kebutuhan pengendalian kemudi yang lebih besar, tetapi konfigurasi akhir berhasil memenuhi kriteria pose tesis pada seluruh 24 catatan nominal.

> **Placeholder Gambar 4.7.** Arena dan strategi parkir dua target, termasuk Goal 1, Goal 2, dan arah perpindahan. `\label{fig:strategi_dua_target}`. Sumber: konfigurasi akhir dan geometri arena; gambar baru belum dibuat.

> **Placeholder Gambar 4.8.** Diagram keadaan strategi parkir, meliputi pendekatan ke Goal 1, pendekatan ke Goal 2, konfirmasi, dan penghentian dengan hold. `\label{fig:state_machine_strategi_parkir}`. Sumber: implementasi runner dan konfigurasi S2; gambar konseptual belum dibuat.

> **Placeholder Gambar 4.9.** Contoh galat posisi dan orientasi selama konfirmasi serta hold. `\label{fig:konfirmasi_hold_nominal}`. Sumber: log lintasan frozen baseline; visualisasi historis tersedia pada artefak validasi.

> **Placeholder Gambar 4.10.** Lintasan nominal representatif untuk offset $0^\circ$, $45^\circ$, dan $60^\circ$ pada sisi kiri dan kanan. `\label{fig:lintasan_nominal_strategi}`. Sumber: catatan lintasan validasi akhir dan plot historis; gambar baru belum dibuat.

Validasi nominal mendukung penggunaan strategi akhir untuk evaluasi Monte Carlo dalam lingkungan simulasi yang didefinisikan. Kesimpulan ini terbatas pada gain yang telah dipilih, dua target yang telah ditetapkan, aturan transisi berbasis jarak, kriteria penerimaan, dan durasi observasi yang digunakan. Hasil tersebut tidak membuktikan konvergensi global, keberhasilan pada kondisi awal arbitrer, clearance geometris sepanjang waktu, atau validasi terhadap robot fisik.

### 4.2.4 Hasil Simulasi Monte Carlo

Validasi nominal pada subbagian sebelumnya menunjukkan bahwa konfigurasi akhir dapat dijalankan pada kondisi awal yang telah ditentukan. Namun, pengujian nominal hanya memberikan satu keadaan awal untuk setiap kelompok skenario. Oleh karena itu, evaluasi Monte Carlo digunakan untuk mengamati variasi kinerja pada domain kondisi awal yang telah ditetapkan. Evaluasi ini tidak mencakup seluruh ketidakpastian robot; sensor, kesalahan lokalisasi, gangguan aktuator, variasi gesekan, toleransi manufaktur, dan gangguan eksternal tidak diacak dalam eksperimen ini.

#### Konfigurasi dan Variasi Kondisi Awal

##### Rancangan eksperimen

Eksperimen terdiri atas dua sisi pendekatan, yaitu LEFT dan RIGHT, serta enam offset orientasi nominal $0^\circ$, $10^\circ$, $15^\circ$, $30^\circ$, $45^\circ$, dan $60^\circ$. Kombinasi tersebut membentuk 12 kelompok skenario. Setiap kelompok berisi sepuluh kondisi awal acak yang diterima. DLM dan BSC kemudian dijalankan pada kondisi awal yang sama, sehingga satu kondisi awal membentuk satu pasangan pengamatan. Dengan demikian, terdapat 120 kondisi awal unik, 120 pasangan, dan 240 eksekusi pengendali.

Perbedaan antara istilah yang digunakan perlu dijaga. Kelompok skenario ditentukan oleh sisi dan offset nominal; kondisi awal acak merupakan satu pose yang telah diterima; eksekusi adalah satu percobaan untuk satu controller; pasangan pengamatan terdiri atas satu eksekusi DLM dan satu eksekusi BSC pada pose yang sama. Percobaan historis yang gagal pada tingkat infrastruktur tidak dihitung sebagai observasi performa.

**Tabel 4.13. Rancangan dan parameter randomisasi Monte Carlo**
`\label{tab:rancangan_monte_carlo}`

| Komponen | Nilai |
|---|---|
| Sisi pendekatan | LEFT dan RIGHT |
| Offset nominal | $0^\circ$, $10^\circ$, $15^\circ$, $30^\circ$, $45^\circ$, $60^\circ$ |
| Kondisi awal diterima per kelompok | 10 |
| Kelompok skenario | 12 |
| Kondisi awal unik | 120 |
| Pengendali | DLM dan BSC |
| Distribusi $\Delta x,\Delta y$ | Uniform $[-0{,}05,0{,}05]$ m |
| Distribusi $\Delta\theta$ | Uniform $[-5^\circ,5^\circ]$ |
| Generator dan seed | NumPy PCG64, seed 42 |

Untuk offset nominal $\varphi$, posisi nominal sisi LEFT adalah $(0{,}25,0{,}15)$ m dengan $\theta_{nom}=\varphi$, sedangkan posisi nominal sisi RIGHT adalah $(2{,}25,0{,}15)$ m dengan $\theta_{nom}=\pi-\varphi$. Pose proposal dibentuk sebagai

\begin{align}
x_0&=x_{nom}+\Delta x,\\
y_0&=y_{nom}+\Delta y,\\
\theta_0&=\operatorname{wrap}(\theta_{nom}+\Delta\theta).
\end{align}

Urutan pengambilan menggunakan generator PCG64 dengan seed 42. Keadaan generator dilanjutkan ketika slot yang tidak layak diganti; tidak dilakukan pengacakan ulang yang bergantung pada hasil controller. Sebelum penyaringan, perturbasi proposal didefinisikan dari distribusi uniform tersebut. Setelah penyaringan, sampel diterima mengikuti distribusi gabungan proposal yang dikondisikan pada domain geometris yang layak. Oleh sebab itu, marginal perturbasi yang diterima tidak dinyatakan sebagai uniform independen.

##### Penyaringan kelayakan geometris

Tidak semua proposal awal dapat digunakan karena sebagian posisi menempatkan geometri pendukung roda di luar batas lantai atau beririsan dengan obstacle fisik yang diperiksa pada prosedur Phase 9A.2. Kriteria yang diterapkan memeriksa proyeksi horizontal keempat geometri collision roda terhadap batas lantai arena dan menolak overlap obstacle sesuai geometri yang disetujui. Overhang chassis non-roda tidak otomatis menjadi alasan penolakan. Tidak ada margin keselamatan tambahan yang diperkenalkan dalam kriteria tersebut.

**Tabel 4.14. Accounting rejection sampling**
`\label{tab:rejection_sampling_monte_carlo}`

| Tahap | Jumlah |
|---|---:|
| Proposal awal | 120 |
| Proposal awal layak | 99 |
| Proposal awal ditolak | 21 |
| Proposal pengganti | 31 |
| Proposal pengganti diterima | 21 |
| Proposal pengganti ditolak | 10 |
| Total proposal | 151 |
| Total proposal ditolak | 31 |
| Kondisi awal akhir diterima | 120 |

Sebanyak 99 kondisi awal yang layak dari proposal awal dipertahankan. Dua puluh satu slot yang tidak layak diisi melalui 31 proposal pengganti, sehingga 21 proposal diterima dan 10 proposal ditolak. Setiap kelompok tetap memiliki sepuluh kondisi awal diterima. Clearance roda minimum pada dataset akhir adalah $0{,}001520943$ m. Angka ini adalah clearance geometris pada inisialisasi, bukan jaminan clearance selama seluruh manuver parkir. Rejection sampling juga bukan penyaringan berdasarkan keberhasilan controller; keputusan dibuat sebelum eksekusi DLM dan BSC.

##### Desain berpasangan dan accounting eksekusi

Kondisi awal yang diterima diberi identifier stabil dan digunakan kembali untuk kedua controller. Audit terhadap identifier pasangan, posisi awal, orientasi awal, kelompok skenario, nomor trial, dan identitas konfigurasi menghasilkan 120 pasangan lengkap tanpa pasangan duplikat atau pasangan yang hilang. Pemasangan ini mengurangi variasi yang semata-mata berasal dari perbedaan pose awal, tetapi tidak menghapus bias akibat domain sampling, pemilihan konfigurasi, atau keterbatasan model.

**Tabel 4.15. Accounting eksekusi Monte Carlo otoritatif**
`\label{tab:accounting_eksekusi_monte_carlo}`

| Komponen | Jumlah |
|---|---:|
| Eksekusi DLM valid | 120 |
| Eksekusi BSC valid | 120 |
| Pasangan lengkap | 120 |
| Catatan eksperimen valid | 240 |
| Peluncuran historis aktual | 241 |
| Kegagalan infrastruktur historis | 1 |
| Rencana belum dieksekusi | 0 |

Perbedaan antara 241 peluncuran historis dan 240 catatan valid berasal dari satu kegagalan infrastruktur yang dipertahankan dalam ledger, tetapi tidak dimasukkan sebagai observasi performa. Setiap kondisi awal diterima memiliki tepat satu hasil DLM dan satu hasil BSC dalam dataset otoritatif. Seluruh catatan yang digunakan memiliki integrasi valid dan data evaluasi lengkap. Tidak ada eksekusi baru dilakukan pada tahap penulisan ini.

Konfigurasi fisika, robot, arena, target, periode controller, batas kecepatan, batas kemudi, strategi penghentian, dan definisi evaluasi sama dengan konfigurasi akhir pada Subbagian 4.2.1--4.2.3. Gain DLM dan BSC juga tidak diubah pada tahap ini. Rincian konfigurasi dan persamaan pengendali telah dijelaskan pada subbagian sebelumnya sehingga tidak diulang seluruhnya di sini.

> **Placeholder Gambar 4.11.** Sebaran 120 kondisi awal acak yang diterima pada arena, dibedakan menurut sisi dan offset nominal. `\label{fig:sebaran_kondisi_awal_monte_carlo}`. Sumber: manifest kondisi awal Phase 9A.2; gambar berasal dari data aktual dan dapat dibuat secara offline.

> **Placeholder Gambar 4.12.** Distribusi $\Delta x$, $\Delta y$, dan $\Delta\theta$ sebelum dan sesudah penyaringan kelayakan. `\label{fig:distribusi_perturbasi_monte_carlo}`. Sumber: manifest proposal dan audit distribusi Phase 9A.2; gambar belum ditempel.

#### Hasil Simulasi DLM

##### Verifikasi dataset dan lintasan

Dataset DLM berisi 120 eksekusi, yaitu sepuluh catatan pada masing-masing dari 12 kelompok skenario. Seluruh catatan memiliki integrasi valid, penerimaan pose akhir, dan penerimaan berkelanjutan selama hold. Penerimaan pose DLM adalah 120/120. Hasil tersebut adalah penerimaan pose berdasarkan toleransi tesis, bukan bukti bahwa seluruh footprint selalu berada di dalam slot atau bahwa lintasan bebas dari overlap geometris planar pada setiap saat.

Lintasan DLM bergerak menuju Goal 1, berpindah ke Goal 2 berdasarkan jarak, lalu menjalani konfirmasi dan hold. Variasi lintasan dalam kelompok berasal dari variasi pose awal yang diterima. Pada kelompok offset besar, variasi posisi dan orientasi awal tetap berada dalam batas proposal yang ditetapkan, tetapi kesimpulan W5 dibatasi pada domain tersebut dan tidak digeneralisasi ke kondisi awal arbitrer.

##### Statistik deskriptif DLM

**Tabel 4.16. Statistik deskriptif utama DLM**
`\label{tab:statistik_dlm_monte_carlo}`

| Metrik | $n$ | Rata-rata | Simpangan baku | Median | Minimum--maksimum | Satuan |
|---|---:|---:|---:|---:|---:|---|
| Galat posisi akhir | 120 | 0,067387 | 0,003307 | 0,068083 | 0,051016--0,070442 | m |
| Galat orientasi akhir | 120 | 2,3811 | 0,9082 | 2,4379 | 0,0187--3,6938 | derajat |
| Deviasi lateral maksimum | 120 | 0,254594 | 0,021786 | 0,262004 | 0,198619--0,285134 | m |
| Percepatan longitudinal maksimum | 120 | 2,595980 | 0,145701 | 2,577055 | 2,274656--2,818267 | m/s$^2$ |
| Rasio panjang lintasan | 120 | 0,951445 | 0,008145 | 0,951681 | 0,926020--0,969730 | tak berdimensi |
| Combined pose settling time$^\ast$ | 120 | 10,3633 | 0,4225 | 10,3000 | 10,0000--12,8000 | s |

$^\ast$Metrik supplementary dengan toleransi penerimaan tesis 0,10 m dan 5 derajat. Settling time posisi-only dengan definisi presisi Bab 2 sebesar 0,01 m tidak terdefinisi pada 120 catatan DLM.

Ringkasan per kelompok menunjukkan bahwa setiap kelompok memiliki sepuluh catatan dan seluruhnya memenuhi penerimaan pose. Keberhasilan geometris gabungan lebih rendah pada beberapa kelompok offset $60^\circ$, yaitu 4/10 pada LEFT_60 dan 8/10 pada RIGHT_60. Hasil geometris ini tidak menggantikan pose acceptance dan dibahas sebagai evaluasi supplementary.

> **Placeholder Gambar 4.13.** Overlay lintasan DLM menurut kelompok offset dengan skala sumbu-$x$ dan sumbu-$y$ yang sama. `\label{fig:lintasan_dlm_monte_carlo}`. Sumber: trajectory CSV Phase 9B.2; gambar turunan data aktual dan belum ditempel.

> **Placeholder Gambar 4.14.** Distribusi galat posisi dan orientasi akhir DLM pada 120 eksekusi. `\label{fig:distribusi_pose_dlm_monte_carlo}`. Sumber: final Monte Carlo metrics; gambar turunan data aktual dan belum ditempel.

#### Hasil Simulasi BSC

##### Verifikasi dataset dan lintasan

Dataset BSC juga berisi 120 eksekusi dan berpasangan lengkap dengan dataset DLM. Seluruh eksekusi BSC memiliki integrasi valid, hold lengkap, penerimaan pose akhir, dan penerimaan berkelanjutan. Penerimaan pose BSC adalah 120/120. Penggunaan skala dan kelompok skenario yang sama penting agar visualisasi BSC tidak memperoleh perlakuan yang lebih menguntungkan daripada DLM.

Lintasan BSC mengikuti urutan target dan aturan transisi yang sama. Perbedaan lintasan yang teramati merupakan keluaran dari struktur pengendali BSC pada konfigurasi gain yang telah ditetapkan, bukan akibat penggunaan kondisi awal, arena, atau kriteria evaluasi yang berbeda. W5 hanya melaporkan statistik deskriptif; penilaian komparatif formal ditunda ke subseksi berikutnya.

##### Statistik deskriptif BSC

**Tabel 4.17. Statistik deskriptif utama BSC**
`\label{tab:statistik_bsc_monte_carlo}`

| Metrik | $n$ | Rata-rata | Simpangan baku | Median | Minimum--maksimum | Satuan |
|---|---:|---:|---:|---:|---:|---|
| Galat posisi akhir | 120 | 0,067817 | 0,001670 | 0,067904 | 0,058118--0,071033 | m |
| Galat orientasi akhir | 120 | 1,2298 | 1,1323 | 0,8052 | 0,0105--3,7826 | derajat |
| Deviasi lateral maksimum | 120 | 0,270359 | 0,024370 | 0,278942 | 0,209103--0,304564 | m |
| Percepatan longitudinal maksimum | 120 | 2,611649 | 0,138601 | 2,584540 | 2,307197--2,822660 | m/s$^2$ |
| Rasio panjang lintasan | 120 | 0,943975 | 0,008950 | 0,942800 | 0,926479--0,963032 | tak berdimensi |
| Combined pose settling time$^\ast$ | 120 | 10,3400 | 0,2461 | 10,3000 | 10,0000--11,8000 | s |

$^\ast$Settling time posisi-only presisi Bab 2 tidak terdefinisi pada 120 catatan BSC.

Pada tingkat kelompok, seluruh kelompok BSC memiliki sepuluh penerimaan pose. Keberhasilan geometris gabungan pada kelompok LEFT_60 adalah 7/10 dan pada RIGHT_60 adalah 8/10; kelompok lain memiliki 10/10. Perbedaan ini merupakan hasil evaluasi geometris sampled dan tidak boleh diringkas sebagai bukti tabrakan fisik atau keselamatan kontinu.

**Tabel 4.18. Ringkasan penerimaan dan evaluasi geometris Monte Carlo**
`\label{tab:ringkasan_penerimaan_monte_carlo}`

| Pengendali | Penerimaan pose | Containment akhir | Containment selama hold | Sampled obstacle avoidance | Overlap planar positif |
|---|---:|---:|---:|---:|---:|
| DLM | 120/120 | 120/120 | 120/120 | 112/120 | 8 |
| BSC | 120/120 | 120/120 | 120/120 | 115/120 | 5 |

Tiga belas eksekusi memiliki overlap planar positif dalam evaluasi geometris, seluruhnya bukan bukti langsung adanya tabrakan fisik. Catatan collision simulator historis menunjukkan nol unexpected physical collision event. Perbedaan antara pose acceptance, containment footprint, sampled obstacle avoidance, dan collision simulator dipertahankan karena masing-masing menggunakan objek evaluasi yang berbeda. Analisis statistik dan interpretasi komparatif atas metrik tersebut tidak dilakukan dalam W5.

> **Placeholder Gambar 4.15.** Overlay lintasan BSC menurut kelompok offset dengan skala spasial yang identik dengan Gambar 4.13. `\label{fig:lintasan_bsc_monte_carlo}`. Sumber: trajectory CSV Phase 9B.2; gambar turunan data aktual dan belum ditempel.

> **Placeholder Gambar 4.16.** Distribusi galat posisi dan orientasi akhir BSC pada 120 eksekusi. `\label{fig:distribusi_pose_bsc_monte_carlo}`. Sumber: final Monte Carlo metrics; gambar turunan data aktual dan belum ditempel.

Hasil Monte Carlo pada subbagian ini menetapkan dataset deskriptif yang digunakan untuk analisis komparatif berikutnya. Kesimpulan yang dapat diberikan pada tahap ini terbatas pada kelengkapan dataset, variasi deskriptif dalam domain kondisi awal yang diterima, dan pemisahan yang jelas antara penerimaan pose dan evaluasi geometris. Tidak dilakukan pengujian hipotesis, klaim keunggulan controller, klaim konvergensi global, atau klaim validasi robot fisik pada tahap ini.

### 4.2.5 Perbandingan Kinerja DLM dan BSC

Perbandingan kinerja dilakukan menggunakan 120 pasangan kondisi awal yang sama. Setiap pasangan terdiri atas satu observasi DLM dan satu observasi BSC dengan identifier kondisi awal, posisi, orientasi, kelompok skenario, dan konfigurasi simulasi yang identik. Perbedaan berpasangan untuk metrik $M$ didefinisikan sebagai

\begin{equation}
d_i=M_{\mathrm{DLM},i}-M_{\mathrm{BSC},i},
\label{eq:paired_difference_w6}
\end{equation}

dengan $i=1,\ldots,120$. Nilai negatif umumnya menguntungkan DLM untuk metrik galat, deviasi lateral, percepatan, dan waktu; untuk rasio panjang lintasan dan clearance, arah yang menguntungkan dibahas secara terpisah karena nilai yang lebih besar lebih dekat dengan tujuan metrik tersebut.

Keluarga hipotesis primer dipertahankan seperti analisis sebelumnya dan terdiri atas galat posisi akhir, galat orientasi akhir, deviasi lateral maksimum, percepatan longitudinal maksimum, dan rasio panjang lintasan. Pengujian utama menggunakan paired t-test dengan $\alpha=0{,}05$ dan koreksi Holm pada lima hipotesis. Interval bootstrap yang dilaporkan menggunakan 20.000 resampling berpasangan, seed 9025, dan stratifikasi pada 12 kelompok skenario. Analisis paired berstrata dan Wilcoxon digunakan sebagai analisis sensitivitas, bukan untuk menggantikan pengujian primer setelah hasil diketahui. Normalitas yang relevan adalah normalitas distribusi $d_i$, bukan normalitas masing-masing distribusi controller secara terpisah.

**Tabel 4.19. Ringkasan statistik primer perbedaan berpasangan**
`\label{tab:hasil_statistik_primer_w6}`

| Metrik | Rata-rata DLM | Rata-rata BSC | $\bar d$ | IK 95% bootstrap berstrata | $p$ mentah paired t-test | $p$ Holm | $d_z$ | Keputusan primer |
|---|---:|---:|---:|---|---:|---:|---:|---|
| Galat posisi (m) | 0,067387 | 0,067817 | $-0,000430$ | $[-0,000742;-0,000123]$ m | 0,054234 | 0,108468 | $-0,1775$ | Tidak signifikan setelah Holm |
| Galat orientasi (derajat) | 2,3811 | 1,2298 | 1,1514 | $[0,9766;1,3266]$ derajat | $8,84\times10^{-12}$ | $2,65\times10^{-11}$ | 0,6909 | Signifikan; galat BSC lebih kecil |
| Deviasi lateral (m) | 0,254594 | 0,270359 | $-0,015764$ | $[-0,015988;-0,015544]$ m | $3,21\times10^{-92}$ | $1,61\times10^{-91}$ | $-5,6345$ | Signifikan; deviasi DLM lebih kecil |
| Percepatan longitudinal (m/s$^2$) | 2,595980 | 2,611649 | $-0,015669$ | $[-0,032482;0,001370]$ m/s$^2$ | 0,089288 | 0,108468 | $-0,1564$ | Tidak signifikan setelah Holm |
| Rasio panjang lintasan | 0,951445 | 0,943975 | 0,007470 | $[0,007160;0,007780]$ | $3,65\times10^{-47}$ | $1,46\times10^{-46}$ | 2,1776 | Signifikan; rasio DLM lebih besar |

Ukuran efek $d_z=\bar d/s_d$ dihitung dari simpangan baku perbedaan berpasangan. Kolom interval pada tabel adalah IK 95% dari bootstrap berstrata dengan 20.000 replikasi, bukan IK parametrik dari paired t-test. Interval tersebut adalah interval ketidakpastian statistik, bukan batas kesetaraan rekayasa. Koreksi Holm diterapkan pada lima nilai $p$ dari paired t-test; nilai $p$ yang kecil tidak menyatakan probabilitas bahwa suatu controller pasti lebih unggul.

Untuk galat posisi, IK 95% parametrik dari pooled paired t-test adalah $[-0{,}000864;0{,}000004]$ m. Sebagai pembanding, uji paired t-test pooled menghasilkan $p=0{,}054234$ dan $p$ Holm $=0{,}108468$. Analisis paired berstrata dengan bobot strata sama menghasilkan $p=0{,}015608$, $p$ Holm sensitivity $=0{,}031216$, dan IK 95% $[-0{,}000772;-0{,}000088]$ m, sedangkan IK bootstrap berstrata pada Tabel 4.19 adalah $[-0{,}000742;-0{,}000123]$ m. Ketiga interval tersebut tidak berasal dari prosedur inferensi yang sama: interval pooled menggunakan asumsi t pada seluruh perbedaan, analisis berstrata mengestimasi variasi dalam strata, dan bootstrap membentuk distribusi empiris dari resampling pasangan di dalam strata. Karena itu, IK bootstrap yang tidak melintasi nol tidak dengan sendirinya membatalkan keputusan uji primer pooled yang tidak menolak setelah koreksi Holm. IK tersebut juga belum dikoreksi untuk simultanitas lima hipotesis.

**Tabel 4.20. Ringkasan statistik supplementary**
`\label{tab:hasil_statistik_supplementary_w6}`

| Metrik | Estimasi DLM--BSC | IK 95% | Metode uji utama | $p$ mentah | $p$ Holm | Kesimpulan |
|---|---:|---|---|---:|---:|---|
| Combined pose settling time (s) | $0{,}023333$ s | $[-0{,}005657;0{,}052323]$ s | Paired t berstrata, bobot strata sama | 0,109202 | 0,218404 | Tidak signifikan setelah Holm |
| Minimum sampled geometric clearance (m) | $-0{,}004143$ m | $[-0{,}004370;-0{,}003916]$ m | Paired t berstrata, bobot strata sama | $1{,}38\times10^{-21}$ | $4{,}13\times10^{-21}$ | Signifikan; clearance BSC lebih besar |
| Sampled planar obstacle avoidance | $-0{,}025$ atau $-2{,}5$ poin persentase | $[-0{,}071323;0{,}025087]$ | Exact two-sided McNemar | 0,250000 | 0,250000 | Tidak signifikan |

Untuk dua metrik kontinu, interval pada Tabel 4.20 adalah interval berstrata dan estimasinya menggunakan perbedaan DLM dikurangi BSC. Untuk obstacle avoidance, estimasi adalah selisih proporsi berpasangan, bukan ukuran efek kontinu; intervalnya merupakan batas konservatif untuk probabilitas pasangan discordant. Nilai $p$ McNemar tidak diperlakukan sebagai $p$ dari uji kontinu berstrata.

#### Galat Posisi Akhir

Galat posisi akhir dihitung terhadap Goal 2 dari titik tengah gandar belakang. Rata-rata DLM adalah $0{,}067387$ m dengan simpangan baku $0{,}003307$ m, sedangkan BSC memiliki rata-rata $0{,}067817$ m dengan simpangan baku $0{,}001670$ m. Perbedaan rata-rata sebesar $-0{,}00043024$ m atau $-0{,}43024$ mm; jika dinyatakan relatif terhadap rata-rata BSC, perbedaannya sekitar $-0{,}634\%$.

Paired t-test pooled menghasilkan $p=0{,}054234$, sedangkan nilai Holm pada keluarga primer adalah $p=0{,}108468$. Dengan demikian, analisis primer tidak menolak hipotesis nol pada taraf 5%. Hasil ini tidak menyatakan bahwa kedua controller ekuivalen. Analisis paired berstrata berbobot sama menghasilkan perbedaan titik yang sama, $p=0{,}015608$, dan IK 95% $[-0{,}000772;-0{,}000088]$ m; setelah koreksi Holm yang terpisah untuk keluarga sensitivitas lima metrik, nilainya $p_{\mathrm{Holm}}=0{,}031216$. IK bootstrap berstrata adalah $[-0{,}000742;-0{,}000123]$ m. Perbedaan indikasi tersebut berasal dari estimator ketidakpastian pooled parametrik, analisis berstrata, dan bootstrap yang berbeda, bukan dari perubahan data.

Verifikasi Wilcoxon menggunakan 120 perbedaan galat posisi berpresisi float64. Tidak terdapat perbedaan nol (120 nonzero), sehingga seluruh pasangan diberi peringkat berdasarkan nilai absolut dengan peringkat rata-rata untuk ties; tidak ada pembulatan tambahan. Konvensi nol adalah `zero_method="wilcox"`, hipotesis alternatif dua sisi, koreksi kontinuitas tidak digunakan, dan interpretasi location-shift memerlukan asumsi simetri. Pada SciPy 1.16.2, metode aktual `method="auto"`/aproksimasi asimtotik memberikan $p=0{,}4522823605$, yang dibulatkan menjadi $0{,}452282$ pada pelaporan. Nilai tersebut adalah hasil uji signed-rank, bukan uji kesamaan rata-rata. Perbedaan angka historis yang berdekatan harus ditelusuri ke presisi tampilan atau metode yang diminta; untuk galat posisi, artefak Phase 9C--9D.4 konsisten pada nilai di atas. Berbeda dari kasus percepatan longitudinal, tidak ada nol atau ties yang membuat metode eksak menjadi tidak berlaku pada dataset galat posisi; konvensi metode tetap dicatat agar reproduksinya eksplisit.

Besarnya perbedaan sekitar 0,43 mm jauh lebih kecil daripada toleransi penerimaan posisi 0,10 m. Namun, tanpa margin engineering yang ditetapkan sebelumnya dan tanpa sistem lokalisasi fisik yang tervalidasi, hasil ini tidak dapat digunakan untuk menyatakan penting atau tidak pentingnya perbedaan pada robot nyata.

#### Galat Orientasi Akhir

Rata-rata galat orientasi absolut terbungkus DLM adalah $2{,}3811^\circ$, sedangkan BSC adalah $1{,}2298^\circ$. Selisih DLM dikurangi BSC adalah $1{,}1514^\circ$; dengan DLM sebagai penyebut, galat orientasi BSC lebih rendah sekitar $48{,}35\%$. Perbedaan tersebut berada di bawah batas penerimaan orientasi $5^\circ$ untuk rata-rata kedua controller, tetapi ukuran efeknya cukup besar pada skala distribusi perbedaan ($d_z=0{,}6909$).

Hasil paired t-test menghasilkan $p=8{,}84\times10^{-12}$ dan $p$ Holm $2{,}65\times10^{-11}$. Dengan definisi hipotesis primer, perbedaan ini signifikan dan mendukung galat orientasi yang lebih kecil pada BSC dalam domain kondisi awal yang diuji. Kesimpulan tersebut terbatas pada metrik orientasi; tidak berarti BSC unggul pada seluruh aspek parkir atau bahwa mekanisme penyebabnya dapat ditentukan hanya dari perbandingan statistik.

#### Settling Time

Settling time posisi-only sesuai definisi presisi Bab 2 menggunakan toleransi posisi $0{,}01$ m, target akhir, dan pemenuhan berkelanjutan sampai titik akhir observasi. Hasil evaluasi penutupan menunjukkan bahwa metrik ini tidak terdefinisi pada 120 catatan DLM maupun 120 catatan BSC. Nilai yang tidak terdefinisi tidak diganti dengan nol, waktu timeout, atau penalti numerik, sehingga tidak dilakukan uji berpasangan atas metrik presisi tersebut.

Sebagai metrik tambahan, combined pose settling time menggunakan Goal 2, rear-axle midpoint, toleransi posisi $0{,}10$ m, toleransi orientasi $5^\circ$, dan seluruh sampel sampai akhir observasi termasuk periode penahanan terminal. Jika $t_j$ adalah sampel yang memenuhi fase Goal 2, $e_p(t_j)$ adalah galat posisi, dan $e_\theta(t_j)$ adalah galat orientasi terbungkus, maka

\begin{equation}
t_{\mathrm{settle}}=\min\left\{t_j:\;e_p(t_k)\leq0{,}10\ \mathrm{m}\ \land\ |e_\theta(t_k)|\leq5^\circ\ \text{untuk setiap }t_k\geq t_j\right\}.
\label{eq:combined_settling_time_w6}
\end{equation}

Apabila himpunan kandidat tersebut kosong, settling time dinyatakan undefined. Perhitungan menggunakan timestamp terukur dengan interval pengamatan controller 0,1 s, memasukkan keseluruhan holding period, dan tidak menginterpolasi di antara sampel. Dengan demikian, persamaan tersebut menyatakan persistence pada observasi diskret, bukan persistence kontinu. Metrik ini berbeda dari durasi konfirmasi terminal, waktu pemicu, dan durasi total.

Rata-rata combined pose settling time adalah 10,3633 s untuk DLM dan 10,3400 s untuk BSC, dengan perbedaan DLM--BSC sebesar $0,02333$ s. Analisis stratified supplementary menghasilkan $p=0,109202$, IK 95% $[-0,005657;0,052323]$ s, dan $p$ Holm $0,218404$. Perbedaan rata-rata dapat lebih kecil daripada interval sampling karena merupakan agregasi 120 pasangan, tetapi hal tersebut tidak berarti bahwa waktu individual diukur dengan resolusi lebih halus dari timestamp yang tersedia.

Untuk metrik posisi saja pada toleransi $0{,}10$ m, rata-rata settling time adalah 10,2842 s untuk DLM dan 10,3158 s untuk BSC. Untuk metrik orientasi saja pada toleransi $5^\circ$, rata-ratanya adalah 9,4842 s untuk DLM dan 9,1317 s untuk BSC. Angka-angka ini merupakan deskripsi tambahan dan tidak menggantikan combined pose settling time. Sebaliknya, settling time posisi saja dengan toleransi presisi Bab 2 sebesar $0{,}01$ m tetap tidak terdefinisi untuk 120 catatan DLM dan 120 catatan BSC.

#### Deviasi Lateral Maksimum

Deviasi lateral maksimum adalah nilai absolut terbesar dari jarak silang lintasan terhadap garis referensi yang menghubungkan posisi awal rear axle terukur dengan Goal 2. Oleh karena itu, metrik ini merepresentasikan penyimpangan geometris maksimum dari garis referensi; metrik tersebut tidak identik dengan osilasi, getaran, atau ketidakstabilan.

Rata-rata DLM adalah $0{,}254594$ m dan BSC $0{,}270359$ m. Perbedaan $-0{,}015764$ m menunjukkan nilai DLM lebih kecil. Jika reduksi DLM dihitung relatif terhadap rata-rata BSC, nilainya sekitar $5{,}831\%$. Paired t-test menghasilkan $p=3{,}21\times10^{-92}$ dan $p$ Holm $1{,}61\times10^{-91}$ dengan $d_z=-5{,}6345$. Hasil ini menunjukkan perbedaan statistik yang kuat pada metrik geometri lintasan, tetapi tidak berarti seluruh deviasi tersebut merupakan gerak osilasi yang tidak diinginkan. Deviasi yang lebih kecil juga tidak otomatis menyiratkan clearance obstacle yang lebih besar.

#### Percepatan Maksimum

Percepatan longitudinal maksimum dihitung dari kecepatan longitudinal aktual dan timestamp pengukuran dengan prosedur diferensiasi evaluator. Nilai dilaporkan sebagai maksimum absolut pada interval evaluasi yang ditetapkan, dengan penanganan sampel awal dan hold mengikuti definisi authoritative.

Rata-rata DLM adalah $2{,}595980$ m/s$^2$ dan BSC $2{,}611649$ m/s$^2$. Perbedaan DLM--BSC sebesar $-0{,}015669$ m/s$^2$ atau sekitar $0{,}604\%$ lebih rendah relatif terhadap BSC. Paired t-test menghasilkan $p=0{,}089288$ dan $p$ Holm $0{,}108468$, sehingga tidak signifikan setelah koreksi. IK bootstrap mencakup nol. Hasil ini tidak cukup untuk menyimpulkan bahwa salah satu controller menghasilkan gerak yang lebih halus secara umum.

Maksimum angular acceleration dan jerk tersedia sebagai metrik supplementary dalam dataset, tetapi bukan bagian dari keluarga hipotesis primer. Keduanya harus dipisahkan dari percepatan longitudinal dan tidak digabungkan menjadi satu nilai percepatan.

#### Rasio Panjang Lintasan

Rasio panjang lintasan menggunakan definisi tesis

\begin{equation}
R_L=\frac{S_{\mathrm{ideal}}}{S_{\mathrm{actual}}}.
\label{eq:path_ratio_w6}
\end{equation}

Panjang ideal adalah jarak Euclidean dari posisi awal rear axle terukur ke Goal 2, sedangkan panjang aktual adalah jumlah jarak antarposisi rear axle berturutan pada interval evaluasi. Rasio ini tidak diperlakukan sebagai efisiensi energi atau bukti bahwa garis lurus merupakan lintasan feasible nonholonomik yang optimal.

Rata-rata $R_L$ DLM adalah 0,951445 dan BSC 0,943975. Perbedaan DLM--BSC adalah 0,007470, sekitar 0,785% relatif terhadap rata-rata BSC. Paired t-test menghasilkan $p=3{,}65\times10^{-47}$ dan $p$ Holm $1{,}46\times10^{-46}$ dengan $d_z=2{,}1776$. Dalam definisi ini, rasio DLM yang lebih besar menunjukkan panjang aktualnya lebih dekat terhadap jarak referensi ideal yang dipilih, tetapi tidak menyatakan optimalitas lintasan atau konsumsi energi.

#### Tingkat Keberhasilan Stabilisasi Pose

Keberhasilan pose menggunakan toleransi tesis posisi $0{,}10$ m dan orientasi $5^\circ$. DLM dan BSC masing-masing mencapai 120/120 penerimaan pose dan 120/120 penerimaan berkelanjutan. Tabel kontingensi berpasangan memiliki 120 pasangan berhasil oleh kedua controller, tanpa pasangan yang hanya berhasil pada salah satu controller dan tanpa pasangan yang gagal keduanya.

Interval Wilson 95% untuk masing-masing proporsi observasi adalah $[0{,}96898;1{,}00000]$, sedangkan interval binomial eksak adalah $[0{,}96973;1{,}00000]$. Selisih tingkat keberhasilan berpasangan yang teramati adalah $0$ poin persentase. Batas konservatif eksak 95% untuk selisih pasangan adalah $[-0{,}035858;0{,}035858]$, yang dibangun dari batas satu sisi Clopper--Pearson dengan koreksi Bonferroni pada probabilitas discordant. Exact two-sided McNemar menghasilkan $p=1{,}0$ karena tidak terdapat pasangan discordant. Hasil observasi 100% tidak menyatakan probabilitas populasi 100% dan tidak membuktikan equivalence. Kesimpulan ini juga hanya berlaku pada domain kondisi awal dan prosedur sampling yang diuji.

#### Evaluasi Geometris Parkir

Pose acceptance tidak sepenuhnya menggambarkan geometri parkir. Evaluasi supplementary memproyeksikan geometri collision/physical envelope yang ditetapkan ke bidang horizontal dan mengevaluasinya pada sampel lintasan. Metrik yang dibedakan adalah containment footprint pada observasi akhir, containment selama hold, sampled planar obstacle avoidance, minimum clearance, overlap planar positif, dan event collision fisik simulator.

Containment footprint akhir adalah 120/120 untuk DLM dan BSC, demikian pula containment selama hold. Hasil ini tidak menyatakan bahwa footprint berada di dalam slot sepanjang fase pendekatan. Sampled planar obstacle avoidance adalah 112/120 untuk DLM dan 115/120 untuk BSC. Kontingensi berpasangan untuk metrik ini adalah 112 pasangan sama-sama berhasil, 0 pasangan hanya DLM berhasil, 3 pasangan hanya BSC berhasil, dan 5 pasangan sama-sama tidak berhasil. Selisih tingkat keberhasilan berpasangan adalah $-0{,}025$, atau $-2{,}5$ poin persentase untuk DLM--BSC, dengan IK konservatif 95% $[-0{,}071323;0{,}025087]$. Interval ini dibangun dari probabilitas pasangan discordant, bukan dengan mengurangkan dua interval Wilson individual. Exact McNemar menghasilkan $p=0{,}25$; karena itu, tambahan tiga keberhasilan BSC tidak dipresentasikan sebagai keunggulan statistik.

Seluruh overlap planar positif terjadi pada kelompok nominal $60^\circ$. Pada LEFT_60, DLM memiliki 4/10 dan BSC 7/10 keberhasilan avoidance; pada RIGHT_60, keduanya memiliki 8/10. Kelompok lain memiliki 10/10 untuk masing-masing controller. Catatan tersebut merepresentasikan eksekusi, bukan jumlah sampel overlap; beberapa eksekusi memiliki banyak sampel overlap berturutan. Overlap planar dipertahankan sebagai temuan geometris dan tidak diklasifikasikan sebagai tabrakan fisik terkonfirmasi.

Rata-rata minimum clearance sampled adalah 0,015468 m untuk DLM dan 0,019611 m untuk BSC, dengan perbedaan DLM--BSC sebesar $-0,004143$ m. Clearance BSC lebih besar sekitar $26,784\%$ relatif terhadap rata-rata DLM. Analisis stratified supplementary menghasilkan $p=1{,}38\times10^{-21}$, IK 95% $[-0,004370;-0,003916]$ m, dan $p$ Holm $4{,}13\times10^{-21}$. Nilai clearance nol dipertahankan dan tidak diubah menjadi penetration depth.

Terdapat nol unexpected physical collision events dalam catatan simulator, sedangkan evaluasi geometris menemukan 13 eksekusi dengan overlap planar positif. Kedua hasil ini tidak bertentangan secara definisi karena didasarkan pada konstruksi evaluasi yang berbeda: overlap berasal dari proyeksi horizontal berbasis sampel, sedangkan event simulator bergantung pada collision geometry tiga dimensi, state dinamik, dan definisi contact event. Penyebab spesifik perbedaan tersebut tidak dipastikan lebih lanjut pada subsection ini. Oleh karena itu, hasil ini tidak membuktikan continuous-time collision-free motion maupun tabrakan fisik pada 13 eksekusi tersebut.

> **Placeholder Gambar 4.17.** Perbandingan berpasangan galat posisi dan orientasi akhir DLM--BSC dengan jumlah pasangan $n=120$. `\label{fig:paired_pose_comparison_w6}`. Sumber: consolidated evaluation dataset; gambar turunan data aktual dan belum ditempel.

> **Placeholder Gambar 4.18.** Perbandingan metrik supplementary settling time dan minimum clearance dengan arah favorable yang diberi anotasi. `\label{fig:supplementary_comparison_w6}`. Sumber: final supplementary statistical results; gambar turunan data aktual dan belum ditempel.

> **Placeholder Gambar 4.19.** Perbandingan tingkat keberhasilan pose dan sampled geometric avoidance berdasarkan pasangan yang sama. `\label{fig:success_comparison_w6}`. Sumber: final binary outcome analysis; gambar turunan data aktual dan belum ditempel.

Secara keseluruhan, analisis primer menunjukkan perbedaan pada galat orientasi, deviasi lateral, dan rasio panjang lintasan setelah koreksi Holm, sedangkan galat posisi dan percepatan longitudinal tidak signifikan pada analisis primer. Analisis supplementary menunjukkan perbedaan clearance, tetapi tidak menunjukkan perbedaan signifikan pada combined pose settling time atau paired geometric success. Hasil tersebut bukan dasar untuk menyatakan equivalence atau superioritas universal. Kesimpulan komparatif tetap dibatasi oleh distribusi kondisi awal feasible, definisi metrik, sifat sampled dari evaluasi geometris, serta status simulasi yang belum menggantikan validasi robot fisik.

### 4.2.6 Analisis Hasil Simulasi

#### Interpretasi Hasil Analisis Statistik

Hasil perbandingan menunjukkan bahwa DLM dan BSC memiliki karakteristik kinerja yang berbeda pada metrik yang diuji. Kedua controller memenuhi kriteria penerimaan pose pada seluruh 120 pasangan kondisi awal. Namun, keberhasilan pose tersebut tidak berarti bahwa kedua controller memiliki respons yang sama atau telah terbukti ekuivalen. Pada keluarga hipotesis primer, BSC menghasilkan galat orientasi yang lebih kecil, sedangkan DLM menghasilkan deviasi lateral yang lebih kecil dan rasio panjang lintasan yang lebih tinggi. Galat posisi akhir dan percepatan longitudinal maksimum tidak menunjukkan perbedaan signifikan setelah koreksi Holm. Pada evaluasi supplementary, BSC memiliki rerata minimum clearance yang lebih besar, sedangkan perbedaan combined pose settling time dan keberhasilan geometric avoidance tidak signifikan setelah koreksi keluarga supplementary.

Perbedaan galat posisi rata-rata hanya $0{,}43024$ mm dengan arah DLM lebih kecil. Nilai ini sangat kecil dibandingkan toleransi penerimaan posisi sebesar $0{,}10$ m. Galat orientasi berbeda sebesar $1{,}1514^\circ$, sedangkan batas penerimaan orientasi adalah $5^\circ$. Deviasi lateral berbeda sebesar $15{,}764$ mm dan minimum clearance berbeda sebesar $4{,}143$ mm. Perbedaan percepatan longitudinal hanya $0{,}015669$ m/s$^2$, sementara perbedaan combined pose settling time sebesar $0{,}02333$ s. Angka-angka tersebut menunjukkan besar perbedaan dalam satuan fisik, tetapi tidak tersedia margin perbedaan penting secara rekayasa yang ditetapkan sebelum analisis. Oleh sebab itu, signifikansi statistik tidak diterjemahkan secara otomatis menjadi kepentingan praktis.

Efek standar pada deviasi lateral adalah $d_z=-5{,}6345$. Nilai ini menunjukkan bahwa perbedaan berpasangan relatif konsisten terhadap simpangan baku perbedaan, bukan bahwa manfaat rekayasa DLM bernilai 5,6 kali lipat. Metrik deviasi lateral sendiri adalah jarak maksimum lintasan terhadap garis yang menghubungkan posisi awal rear axle terukur dan Goal 2. Metrik tersebut tidak identik dengan osilasi, getaran, atau ketidakstabilan. Interpretasi engineering tetap perlu mempertimbangkan lebar robot, batas steering, dimensi slot, dan ketidakpastian model.

Inferensi galat posisi sensitif terhadap prosedur analisis. Analisis primer pooled menghasilkan $p=0{,}054234$ dan $p$ Holm $=0{,}108468$, sehingga hipotesis primer tidak ditolak. Analisis berstrata berbobot sama menghasilkan $p=0{,}015608$ dan $p$ Holm sensitivity $=0{,}031216$, sedangkan IK bootstrap berstrata adalah $[-0{,}000742;-0{,}000123]$ m. Wilcoxon untuk 120 perbedaan nonzero menghasilkan $p=0{,}452282$. Perbedaan ini terjadi karena pooled t-test, estimasi varians dalam strata, bootstrap, dan signed-rank test menggunakan asumsi serta estimator ketidakpastian yang berbeda. Hasil berstrata tidak menggantikan analisis primer yang telah ditetapkan. Temuan yang paling hati-hati adalah bahwa kesimpulan inferensial galat posisi bergantung pada prosedur analisis, sedangkan besar perbedaan tetap submilimeter relatif terhadap toleransi posisi.

Tingkat keberhasilan pose yang sama-sama 100% juga tidak membuktikan kesetaraan populasi. Observasi tersebut hanya menunjukkan bahwa 120 pasangan yang diuji semuanya memenuhi kriteria yang ditetapkan. Ketidakpastian proporsi populasi tetap ada, sebagaimana ditunjukkan oleh interval proporsi individual dan batas konservatif untuk selisih probabilitas pasangan. Selain itu, keberhasilan pose tidak sama dengan keberhasilan geometris: footprint containment, clearance, dan overlap planar merupakan objek evaluasi yang berbeda.

#### Pengaruh Variasi Kondisi Awal

Dataset terdiri atas 12 kelompok skenario, yaitu dua sisi pendekatan dan enam nominal orientation offset, dengan sepuluh kondisi awal feasible yang diterima pada setiap kelompok. Nilai nominal tersebut tidak boleh diperlakukan sebagai heading aktual yang sama untuk seluruh trial. Rejection sampling mengondisikan proposal awal pada kriteria kelayakan geometri, sehingga hasil Monte Carlo berlaku pada distribusi kondisi awal feasible bersyarat. Sampel yang ditolak bukan kegagalan controller dan marginal perturbasi tidak diasumsikan tetap independen uniform.

Secara deskriptif, seluruh kelompok selain nominal $60^\circ$ memiliki 10/10 sampled geometric avoidance untuk kedua controller. Pada LEFT_60, avoidance DLM adalah 4/10 dan BSC 7/10; pada RIGHT_60, keduanya 8/10. Combined pose settling time kelompok LEFT_60 dan RIGHT_60 juga cenderung lebih besar daripada kelompok offset rendah, khususnya DLM LEFT_60 dengan rerata 11,11 s. Minimum clearance terkecil terdapat pada kelompok besar-offset tersebut. Pola ini konsisten dengan meningkatnya tuntutan manuver pada sebagian kondisi awal, tetapi tidak menetapkan bahwa nominal offset saja merupakan penyebab tunggal. Posisi dan heading aktual, arah belokan, steering, dan waktu terjadinya kedekatan terhadap region geometri juga ikut menentukan hasil.

Perbandingan LEFT dan RIGHT tidak boleh dianggap sebagai pasangan cermin yang identik. Kedua sisi dibentuk dari distribusi proposal dan penyaringan feasibility masing-masing; kondisi awal aktual dalam pasangan sisi yang berbeda bukan refleksi geometris yang dijamin. Perbedaan deskriptif antar sisi karena itu tidak dapat langsung diatribusikan pada asimetri mekanik, asimetri numerik, atau asimetri controller tanpa analisis tambahan. Tidak dilakukan uji interaksi skenario pada tahap ini.

Konsentrasi overlap pada nominal $60^\circ$ merupakan temuan yang diamati, bukan kesimpulan kausal. Overlap tersebut meliputi 13 eksekusi, yaitu 8 pada DLM dan 5 pada BSC, dan seluruhnya merupakan overlap area positif pada evaluasi planar berbasis sampel. Catatan collision simulator menunjukkan nol unexpected physical collision event. Perbedaan tersebut tidak menunjukkan bahwa simulator pasti melewatkan tabrakan; kedua prosedur menggunakan representasi dan definisi kontak yang berbeda. Dengan demikian, hasil besar-offset digunakan untuk mengidentifikasi kondisi yang memerlukan perhatian geometris, bukan untuk menyatakan kegagalan universal pada offset tersebut.

#### Karakteristik Kinerja DLM dan BSC

Secara teoritis, kedua controller menggunakan error polar $\rho$, $\alpha$, dan $\beta$, dengan hukum kecepatan radial yang sama pada konfigurasi final. BSC menambahkan error bantu $z$ sesuai formulasi backstepping, sedangkan DLM menggunakan koreksi nonlinear yang berbeda. Pole matching menyamakan polinom karakteristik lokal pada asumsi error sudut kecil, $\rho>0$, model kinematik ideal yang belum tersaturasi, dan pendekatan lokal menuju target. Kesamaan pole tersebut hanya menyamakan eigenvalue model lokal. Ia tidak menyamakan matriks keadaan, eigenvector, medan vektor nonlinear, respons transien, steering command, perilaku saturasi, atau lintasan global.

Temuan DLM berupa deviasi lateral rata-rata yang lebih kecil dan rasio panjang lintasan yang lebih tinggi harus dipahami sebagai karakteristik pada konfigurasi serta distribusi kondisi awal yang diuji. Rasio lintasan menggunakan $S_{ideal}/S_{actual}$ dan bukan ukuran energi atau efisiensi mekanis. Di sisi lain, BSC menghasilkan galat orientasi rata-rata dan minimum clearance rata-rata yang lebih baik. BSC juga memiliki jumlah sampled geometric avoidance yang lebih tinggi, tetapi perbedaan binary tersebut tidak signifikan menurut exact McNemar. Data ini mendukung adanya trade-off deskriptif antara beberapa aspek manuver, bukan Pareto-optimality atau keunggulan universal.

Fungsi $\operatorname{sinc}(\alpha)=\sin(\alpha)/\alpha$ dengan perluasan kontinu pada $\alpha=0$ merupakan bagian dari bentuk nonlinear yang digunakan apabila tercantum pada persamaan implementasi. Fungsi ini tidak sama dengan signum. Selain itu, perluasan sinc tidak menghilangkan singularitas koordinat polar pada $\rho=0$ dan tidak menggantikan guard pada penyebut konversi steering Ackermann. Pemisahan ini penting karena stabilitas teoretis dari model ideal tidak secara langsung mencakup saturasi aktuator, diskretisasi waktu, switching waypoint, dan terminal stopping.

Keterbatasan steering dapat dijelaskan secara kinematik melalui

\begin{equation}
\omega_{\mathrm{kin}}=\frac{v}{L}\tan(\delta_v),
\qquad
|\omega_{\mathrm{kin}}|\leq\frac{|v|}{L}\tan(\delta_{v,\max}).
\label{eq:kinematic_yaw_bound_w7}
\end{equation}

Ketika kecepatan longitudinal mendekati nol, batas yaw kinematik tersebut juga mengecil untuk batas steering yang tetap. Hubungan ini konsisten dengan investigasi stagnasi historis, tetapi tidak menjelaskan setiap perbedaan trial. Kecepatan angular ideal dari controller, kecepatan angular yang diizinkan oleh pemetaan kinematik berbatas, dan kecepatan angular aktual terukur adalah tiga besaran berbeda. Kecepatan terukur tidak harus selalu lebih kecil daripada prediksi ideal karena dinamika, kontak, dan transien dapat memengaruhi respons.

Kinerja akhir merupakan hasil gabungan gain, dua target, transisi berbasis jarak, batas aktuator, kriteria penerimaan, konfirmasi, dan holding period. Oleh karena itu, data tidak mengisolasi efek kausal setiap komponen. Nilai galat posisi akhir sekitar $0{,}067$ m tetap dapat memenuhi batas tesis $0{,}10$ m, tetapi tidak berarti robot telah mencapai target secara eksak atau telah terbukti konvergen asimtotik. Holding period hanya memperpanjang observasi setelah terminal trigger dan tidak menjadi bukti stationarity fisik yang tervalidasi.

#### Keterbatasan Simulasi

Model yang digunakan merupakan representasi rigid-body berbasis CAD dengan penyederhanaan pada drivetrain, aktuasi roda belakang, steering mechanism, friction, dan contact response. Internal rack-and-pinion dynamics, backlash, compliance, serta parameter actuator dan friction yang terkalibrasi secara eksperimental belum tersedia. Verifikasi geometri, struktur, dan perilaku numerik simulasi tidak sama dengan validasi model terhadap robot fisik.

State feedback berasal dari simulator. Eksperimen ini tidak mengukur error ArUco, kalibrasi kamera, homography, communication latency, atau localization dropout pada sistem lokalisasi fisik. Sistem fisik yang direncanakan tidak menggunakan encoder roda, odometri roda, atau sensor fusion berbasis odometri. Dengan demikian, hasil tidak dapat dipakai untuk menyatakan bahwa sistem lokalisasi fisik telah tervalidasi.

Domain eksperimen terbatas pada satu konfigurasi robot, satu arena, satu slot, satu target akhir, satu waypoint, dan dua belas strata kondisi awal feasible. Randomisasi hanya berlaku pada pose awal yang lolos penyaringan geometri. DLM dituning sebelum BSC ditentukan melalui pole matching, sementara waypoint dipilih terutama berdasarkan evaluasi DLM. Desain ini mengontrol plant, actuator constraints, target, dan termination strategy agar sama, tetapi tidak membandingkan seluruh keluarga controller setelah optimasi nonlinear independen yang setara.

Keterbatasan statistik meliputi ukuran sampel terbatas, komposisi strata tetap, sensitivitas galat posisi terhadap estimator pooled dan berstrata, serta tidak adanya margin equivalence dan minimum practically important difference yang ditentukan sebelumnya. Temuan nonsignificant tidak dibaca sebagai bukti kesamaan. Sebaliknya, temuan signifikan juga tidak otomatis berarti penting secara rekayasa.

Metrik settling time posisi-only dengan toleransi presisi $0{,}01$ m tidak terdefinisi pada seluruh 240 eksekusi. Metrik tambahan menggunakan toleransi penerimaan tesis, observasi diskret 0,1 s, dan holding period terbatas. Karena itu, hasil tersebut tidak memberikan jaminan persistence kontinu atau settling time pada horizon tak hingga. Perbedaan antara definisi Bab 2 dan metrik tambahan perlu direkonsiliasi pada tahap penyempurnaan metodologi.

Evaluasi geometri harus dibedakan dari pose acceptance. Final footprint containment dan sustained hold containment, sampled planar obstacle avoidance, minimum clearance, serta physical collision event simulator bukan metrik yang sama. Tiga belas eksekusi dengan overlap planar positif merupakan temuan berbasis sampel dan proyeksi dua dimensi; temuan tersebut tidak diklasifikasikan sebagai 13 tabrakan fisik. Demikian pula, nol event collision simulator tidak membuktikan gerak bebas collision secara kontinu.

Terakhir, analisis ini tidak memperluas bukti stabilitas ideal menjadi klaim global untuk sistem hybrid yang tersaturasi. Model continuous-time, controller diskret, batas kecepatan dan steering, switching waypoint, terminal latch, dan dinamika rigid-body memiliki asumsi yang berbeda. Hasil simulasi menunjukkan perilaku pada domain eksperimen yang ditentukan, bukan pembuktian global asymptotic stability atau validasi eksperimen fisik.

> **Placeholder Gambar 4.20.** Tren combined pose settling time dan minimum clearance menurut kelompok offset nominal untuk DLM dan BSC. `\label{fig:tren_skenario_w7}`. Sumber: `final_scenario_summary.csv`; belum ditempel.

> **Placeholder Gambar 4.21.** Lintasan berpasangan DLM dan BSC pada kondisi awal representatif dengan pemilihan median, offset menengah, dan kasus overlap besar-offset. `\label{fig:lintasan_berpasangan_w7}`. Sumber: trajectory CSV Phase 9B.2; belum ditempel.

> **Placeholder Gambar 4.22.** Evolusi error polar pada trial berpasangan terpilih. `\label{fig:error_polar_w7}`. Sumber: authoritative trajectory logs; ketersediaan sinyal perlu diverifikasi saat penggambaran.

> **Placeholder Gambar 4.23.** Perbandingan kecepatan longitudinal, virtual steering, dan steering aktual pada kasus nominal dan besar-offset. `\label{fig:respons_aktuator_w7}`. Sumber: trajectory command/measured fields; belum ditempel.

> **Placeholder Gambar 4.24.** Contoh overlap planar positif pada kelompok nominal $60^\circ$ dengan batas region dan footprint yang terverifikasi. `\label{fig:overlap_planar_w7}`. Sumber: geometric per-sample evidence; bukan bukti collision fisik.

Pembahasan ini mendukung kesimpulan terbatas bahwa kedua hukum kontrol dapat dibandingkan pada plant dan strategi parkir yang sama, serta menghasilkan perbedaan karakteristik yang terukur pada domain kondisi awal feasible. Pembahasan ini belum menyelesaikan validasi localization, validasi robot fisik, atau generalisasi terhadap pose awal di luar domain pengujian. Kesimpulan tersebut menjadi batas interpretasi hasil simulasi dan bukan kesimpulan akhir penelitian.

