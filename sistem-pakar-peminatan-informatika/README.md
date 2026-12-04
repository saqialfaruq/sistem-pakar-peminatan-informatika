# Sistem Pakar Rekomendasi Jalur Belajar dan Peminatan Mahasiswa Informatika

Aplikasi sistem pakar berbasis Command-Line Interface (CLI) untuk membantu mahasiswa Program Studi Informatika menentukan jalur peminatan akademik dan fokus karier yang paling sesuai dengan minat, kompetensi teknis, serta preferensi belajar mereka.

## Identitas Pembuat
- **Nama**: Sapta Aqila Adnanta
- **NIM**: 241011401850
- **Kelas**: 05TPLP012
- **Program Studi**: Teknik Informatika — Universitas Pamulang
- **Mata Kuliah**: Kecerdasan Buatan
- **Format Tugas**: Individu 

---

## 1. Struktur Direktori Proyek

Proyek ini disusun secara modular dengan memisahkan **Basis Pengetahuan (*Knowledge Base*)**, **Mesin Inferensi (*Inference Engine*)**, **Antarmuka Pengguna (*CLI*)**, dan **Skenario Pengujian**:

```text
sistem-pakar-peminatan-informatika/
├── README.md                     # Dokumentasi teknis lengkap & skenario pengujian
├── main.py                       # Antarmuka CLI interaktif & runner pengujian otomatis
├── knowledge_base/
│   └── rules.json                # Basis pengetahuan (fakta, spesialisasi, aturan IF-THEN, CF pakar)
├── engine/
│   ├── __init__.py               # Inisialisasi modul engine
│   └── inference_engine.py       # Implementasi Forward Chaining & Certainty Factor
└── tests/
    └── test_cases.json           # 10 skenario kasus uji beserta ekspektasi hasil
```

---

## 2. Teknologi & Cara Menjalankan

### Prasyarat Lingkungan
- **Python 3.8 atau lebih baru** (menggunakan *standard library* Python: `json`, `pathlib`, `sys`, `typing` tanpa perlu instalasi *library* eksternal).

### Langkah Menjalankan Aplikasi
1. Clone atau unduh repositori proyek ini, lalu masuk ke direktori utama:
   ```bash
   cd sistem-pakar-peminatan-informatika
   ```
2. Jalankan program utama melalui terminal / PowerShell:
   ```bash
   python main.py
   ```
3. Pilih menu yang tersedia di terminal:
   - `1`: **Mulai Konsultasi Peminatan (Interaktif)** — Menjawab 15 indikator minat dengan skala keyakinan `0` hingga `5`.
   - `2`: **Lihat Daftar Basis Pengetahuan** — Menampilkan seluruh kode fakta (`F01`–`F15`) dan aturan produksi (`R01`–`R13`).
   - `3`: **Jalankan 10 Skenario Pengujian** — Mengeksekusi otomatis seluruh data uji di `tests/test_cases.json` dan memverifikasi kesesuaian hasil.
   - `4`: **Keluar** — Menutup aplikasi.

---

## 3. Basis Pengetahuan (*Knowledge Base*)

### Sumber Rujukan Domain
Penyusunan indikator kompetensi, pengelompokan jalur peminatan, dan bobot keyakinan merujuk pada:
1. **ACM/IEEE-CS/AAAI Computing Curricula 2023 (CS2023)** — *Knowledge Areas & Career Tracks in Computer Science*.
2. **Panduan Kurikulum Program Studi Teknik Informatika Berbasis KKNI & OBE**.

### A. Daftar Fakta / Indikator Minat (`F01` – `F15`)

| Kode Fakta | Deskripsi Indikator Minat / Kompetensi |
| :--- | :--- |
| `F01` | Memiliki minat tinggi pada matematika, statistika, dan aljabar linear |
| `F02` | Tertarik membangun model cerdas, prediksi data, atau otomasi berbasis pembelajaran mesin |
| `F03` | Mahir atau suka menulis kode Python untuk pemrosesan data dan algoritma |
| `F04` | Tertarik menganalisis dataset besar dan membuat visualisasi insight bisnis |
| `F05` | Memiliki ketelitian tinggi dalam membersihkan data dan melakukan uji hipotesis statistik |
| `F06` | Suka membangun tampilan antarmuka web/mobile yang interaktif dan responsif |
| `F07` | Tertarik merancang arsitektur backend, REST API, dan manajemen basis data |
| `F08` | Senang melihat hasil pengembangan produk digital yang langsung digunakan pengguna |
| `F09` | Tertarik pada keamanan jaringan, kriptografi, dan perlindungan sistem dari serangan |
| `F10` | Suka menganalisis celah keamanan (*penetration testing*) dan forensik digital |
| `F11` | Memahami sistem operasi Linux, protokol jaringan (TCP/IP), dan administrasi server |
| `F12` | Memiliki kepekaan visual, empati pengguna, dan minat pada riset pengalaman pengguna (UX) |
| `F13` | Suka membuat *wireframe*, prototipe aplikasi, dan menguji alur interaksi produk |
| `F14` | Tertarik pada arsitektur *cloud*, otomatisasi *deployment* (CI/CD), dan orkestrasi kontainer |
| `F15` | Suka mengelola infrastruktur server skala besar agar reliabel dan terukur |

### B. Daftar Jalur Peminatan (`P01` – `P06`)

| Kode | Nama Jalur Peminatan | Fokus Utama & Contoh Mata Kuliah Terkait |
| :--- | :--- | :--- |
| `P01` | **Artificial Intelligence & Machine Learning (AI/ML)** | Kecerdasan Buatan, Machine Learning, Deep Learning, Pengolahan Citra Digital, NLP |
| `P02` | **Data Science & Analytics** | Data Mining, Statistika Probabilitas, Big Data Analytics, Visualisasi Data, SPK |
| `P03` | **Full-Stack Web & Mobile Development** | Pemrograman Web, Pemrograman Mobile, RPL, Basis Data Lanjut, Arsitektur Perangkat Lunak |
| `P04` | **Cyber Security & Digital Forensics** | Keamanan Jaringan, Kriptografi, Ethical Hacking & Pentesting, Forensik Digital |
| `P05` | **UI/UX & Product Design** | Interaksi Manusia dan Komputer (IMK), Desain Antarmuka Pengguna, Riset UX |
| `P06` | **Cloud Computing & DevOps Engineering** | Komputasi Awan, Administrasi Sistem & Jaringan, DevOps & CI/CD, Sistem Terdistribusi |

### C. Tabel Aturan Produksi (*IF-THEN Rules*)

| Rule ID | Premis (*IF*) | Konklusi (*THEN*) | $CF_{	ext{pakar}}$ | Keterangan |
| :--- | :--- | :--- | :---: | :--- |
| `R01` | `F01 AND F02` | `P01` (AI/ML) | `0.85` | Matematika kuat + minat model cerdas |
| `R02` | `F02 AND F03` | `P01` (AI/ML) | `0.80` | Minat model prediksi + pemrograman Python |
| `R03` | `F01 AND F04 AND F05` | `P02` (Data Science) | `0.90` | Statistika + analisis big data + uji hipotesis |
| `R04` | `F03 AND F04` | `P02` (Data Science) | `0.75` | Python pengolahan data + visualisasi insight |
| `R05` | `F06 AND F08` | `P03` (Web/Mobile Dev) | `0.80` | Antarmuka interaktif + orientasi produk siap pakai |
| `R06` | `F07 AND F08` | `P03` (Web/Mobile Dev) | `0.85` | Arsitektur backend/API + produk siap pakai |
| `R07` | `F06 AND F07` | `P03` (Web/Mobile Dev) | `0.90` | Kombinasi frontend dan backend |
| `R08` | `F09 AND F11` | `P04` (Cyber Security) | `0.85` | Keamanan jaringan + penguasaan Linux/TCP-IP |
| `R09` | `F09 AND F10` | `P04` (Cyber Security) | `0.90` | Kriptografi/proteksi + penetration testing |
| `R10` | `F12 AND F13` | `P05` (UI/UX Design) | `0.90` | Empati pengguna + prototyping wireframe |
| `R11` | `F06 AND F12` | `P05` (UI/UX Design) | `0.70` | Antarmuka web/mobile + kepekaan visual |
| `R12` | `F11 AND F14` | `P06` (Cloud & DevOps) | `0.85` | Linux/server + arsitektur cloud & CI/CD |
| `R13` | `F14 AND F15` | `P06` (Cloud & DevOps) | `0.90` | Otomatisasi deployment + infrastruktur skala besar |

---

## 4. Metode Inferensi & Contoh Perhitungan

Aplikasi ini menggabungkan **Forward Chaining** (penalaran maju berbasis data dari fakta pengguna menuju kesimpulan) dengan **Certainty Factor (CF)** untuk mengukur tingkat kepastian rekomendasi.

### Skala Nilai Keyakinan Pengguna ($CF_{	ext{user}}$)
- `0` = Tidak Minat (`0.0`)
- `1` = Kurang Yakin (`0.2`)
- `2` = Sedikit Yakin (`0.4`)
- `3` = Cukup Yakin (`0.6`)
- `4` = Yakin (`0.8`)
- `5` = Sangat Yakin (`1.0`)

### Rumus Matematis Certainty Factor
1. **Perhitungan CF Aturan Tunggal (Premis Konjungsi `AND`)**:
   $$CF(H, E) = \min(CF_{	ext{user}_1}, CF_{	ext{user}_2}, \dots, CF_{	ext{user}_n}) 	imes CF_{	ext{pakar}}$$
2. **Kombinasi CF untuk Hipotesis Kesimpulan yang Sama**:
   $$CF_{	ext{combine}}(CF_1, CF_2) = CF_1 + CF_2 	imes (1 - CF_1)$$

### Contoh Perhitungan Langkah demi Langkah (Kasus `TC01`)
Misalkan seorang mahasiswa memberikan input fakta berikut:
- `F01` (Matematika & Statistika) = **Yakin (`0.8`)**
- `F02` (Model Cerdas & ML) = **Sangat Yakin (`1.0`)**
- `F03` (Pemrograman Python) = **Yakin (`0.8`)**

**Langkah 1 — Penelusuran Forward Chaining**:
- Evaluasi `R01`: `IF F01 AND F02 THEN P01` $
ightarrow$ Kedua fakta ada di *working memory* $
ightarrow$ **Aturan Aktif (`FIRED`)**.
- Evaluasi `R02`: `IF F02 AND F03 THEN P01` $
ightarrow$ Kedua fakta ada di *working memory* $
ightarrow$ **Aturan Aktif (`FIRED`)**.
- Aturan `R03` hingga `R13` tidak aktif karena premisnya tidak terpenuhi seluruhnya.

**Langkah 2 — Perhitungan CF Masing-Masing Aturan Aktif**:
- **Aturan `R01`** ($CF_{	ext{pakar}} = 0.85$):
  $$CF_{R01} = \min(0.8, 1.0) 	imes 0.85 = 0.8 	imes 0.85 = 0.6800$$
- **Aturan `R02`** ($CF_{	ext{pakar}} = 0.80$):
  $$CF_{R02} = \min(1.0, 0.8) 	imes 0.80 = 0.8 	imes 0.80 = 0.6400$$

**Langkah 3 — Kombinasi CF untuk Peminatan `P01` (AI/ML)**:
$$CF_{	ext{combine}}(P01) = 0.6800 + 0.6400 	imes (1 - 0.6800)$$
$$CF_{	ext{combine}}(P01) = 0.6800 + (0.6400 	imes 0.3200) = 0.6800 + 0.2048 = 0.8848 	ext{ (atau } 88.48\%	ext{)}$$

---

## 5. Fitur Penjelasan (*Explanation Facility*)

Setiap kali proses inferensi selesai, aplikasi mencetak bagian **FASILITAS PENJELASAN (EXPLANATION FACILITY)** secara transparan yang mencakup:
1. **Jejak Fakta Terpenuhi (*Working Memory*)**: Menampilkan daftar seluruh fakta yang dipilih pengguna beserta bobot $CF_{	ext{user}}$ masing-masing.
2. **Aturan yang Aktif (*Fired Rules*)**: Menampilkan `Rule ID`, struktur logika `IF ... THEN ...`, deskripsi domain aturan, dan hasil perkalian $\min(CF_{	ext{user}}) 	imes CF_{	ext{pakar}}$.
3. **Rincian Kombinasi CF**: Menampilkan urutan penggabungan skor dari langkah pertama hingga diperoleh nilai $CF_{	ext{final}}$ untuk setiap jalur peminatan yang terdeteksi.

---

## 6. Skenario Pengujian (10 Kasus Uji)

Pengujian dilakukan menggunakan 10 skenario yang tersimpan di `tests/test_cases.json` dan dieksekusi melalui Menu `3` pada aplikasi:

| ID Uji | Skenario Pengujian | Input Fakta ($CF_{	ext{user}}$) | Hasil yang Diharapkan | Keluaran Aplikasi | Status |
| :---: | :--- | :--- | :--- | :--- | :---: |
| `TC01` | Kandidat Kuat AI & ML (*Multi-Rule*) | `F01:0.8, F02:1.0, F03:0.8` | `P01` (`CF = 0.8848`) | `P01` (`CF = 0.8848`) | **SESUAI** |
| `TC02` | Kandidat Data Science & Analytics | `F01:0.8, F03:0.6, F04:1.0, F05:0.8` | `P02` (`CF = 0.8460`) | `P02` (`CF = 0.8460`) | **SESUAI** |
| `TC03` | Kandidat Full-Stack Web & Mobile | `F06:0.8, F07:0.8, F08:1.0` | `P03` (`CF = 0.9677`) | `P03` (`CF = 0.9677`) | **SESUAI** |
| `TC04` | Kandidat Cyber Security & Forensics | `F09:1.0, F10:0.8, F11:0.8` | `P04` (`CF = 0.9104`) | `P04` (`CF = 0.9104`) | **SESUAI** |
| `TC05` | Kandidat UI/UX & Product Design | `F12:1.0, F13:0.8` | `P05` (`CF = 0.7200`) | `P05` (`CF = 0.7200`) | **SESUAI** |
| `TC06` | Kandidat Cloud & DevOps Engineering | `F11:0.8, F14:1.0, F15:0.8` | `P06` (`CF = 0.9104`) | `P06` (`CF = 0.9104`) | **SESUAI** |
| `TC07` | Irisan Frontend & UI/UX (`P03` vs `P05`) | `F06:0.8, F08:0.8, F12:0.6` | `P03` unggul (`0.6400` > `0.4200`) | `P03` (`CF = 0.6400`) | **SESUAI** |
| `TC08` | Irisan AI/ML vs Data Science (CF Rendah) | `F01:0.4, F02:0.4, F04:0.4, F05:0.4` | `P02` unggul (`0.3600` > `0.3400`) | `P02` (`CF = 0.3600`) | **SESUAI** |
| `TC09` | *Edge Case*: Fakta Tunggal Tidak Cukup | `F01:1.0` | Status `no_match` (pesan informatif) | `no_match` (`CF = 0.0000`) | **SESUAI** |
| `TC10` | *Edge Case*: Input Kosong / Semua `0` | `{}` | Status `no_facts` (tanpa *crash*) | `no_facts` (`CF = 0.0000`) | **SESUAI** |
