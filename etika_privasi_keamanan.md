# Analisis Aspek Etika, Bias, Privasi (UU PDP), dan Keamanan Sistem

## 1. Etika Penggunaan Data & Transparansi
- **Atribusi Sumber Data:** Sistem menggunakan korpus resep publik `Sultannn/id_recipe` (`id_recipe_train`) dari Hugging Face yang berlisensi **MIT License**, dengan tetap mencantumkan informasi sumber asli pada dokumentasi dan laporan proyek.
- **Batasan Tujuan Sistem:** Aplikasi dikembangkan sebagai purwarupa (*prototype*) sistem temu kembali informasi (*Information Retrieval*) resep masakan Nusantara untuk keperluan akademik, bukan sebagai rujukan medis, diet klinis, maupun standar gizi mutlak.
- **Keterbukaan Mekanisme Pencarian:** Antarmuka menampilkan metode pencarian aktif (`BM25`, `Dense`, atau `Hybrid`), skor relevansi, waktu eksekusi (`ms`), serta daftar istilah tambahan saat fitur `Query Expansion` diaktifkan agar proses perangkingan dapat ditelusuri pengguna.

---

## 2. Analisis Bias Korpus dan Perangkingan
- **Bias Dominasi Wilayah dan Istilah Populer:** Korpus resep daring cenderung didominasi masakan populer (seperti olahan ayam, sapi, dan ikan tongkol) serta kosakata bahasa Indonesia umum. Istilah kuliner daerah yang lebih spesifik (misalnya *kanil*, *bodin*, atau *surawung*) berpotensi tertinggal apabila belum tercakup dalam kamus `SINONIM_KULINER`.
- **Ambiguitas Sub-token pada Query Expansion:** Perluasan istilah tanpa pemisahan konteks frasa majemuk dapat memicu pergeseran topik, misalnya kueri `"singkong"` yang ikut menarik resep berbahan `"daun singkong"` atau istilah umum seperti `"olahan"` dan `"manis"` yang mendominasi pencocokan leksikal.
- **Bias Panjang Dokumen & Bobot Fusi (`alpha`):** Dokumen resep dengan daftar bahan atau langkah memasak yang panjang berisiko mendapat skor frekuensi kata lebih tinggi. Mitigasi dilakukan melalui normalisasi panjang dokumen pada `BM25Okapi` (`b = 0.75`), pembobotan judul, normalisasi skor Min-Max, serta penyeimbangan skor leksikal dan semantik melalui parameter `alpha`.

---

## 3. Privasi Data & Kepatuhan terhadap UU PDP
- **Kesesuaian dengan UU No. 27 Tahun 2022 (UU PDP):** Pemrosesan data menerapkan prinsip minimisasi data dan pembatasan tujuan (*purpose limitation*), karena sistem hanya mengolah teks resep kuliner publik dan tidak mengumpulkan maupun menyimpan data pribadi sensitif maupun riwayat identitas pengguna.
- **Anonimisasi Entitas Dokumen:** Seluruh dokumen dalam `data/corpus_resep_sample.jsonl` direpresentasikan menggunakan pengenal anonim (`REC_0001`–`REC_3000`), judul bersih (`judul`), dan isi resep (`teks_raw`), tanpa mengekstrak atau mengindeks akun maupun profil pribadi penulis resep asli.

---

## 4. Keamanan Sistem Pencarian
- **Sanitasi Input Kueri:** Masukan teks pengguna dibersihkan melalui ekstraksi token alfanumerik (`re.findall(r"[a-z0-9]+", ...)`) serta pengamanan karakter khusus pola regex (`re.escape`) pada modul `expand_query`, sehingga meminimalkan risiko *regex injection* maupun *Regular Expression Denial of Service* (`ReDoS`).
- **Integritas Korpus & Artefak Lokal:** Penyusunan korpus menerapkan penghapusan data kosong (`NaN`), deduplikasi teks eksak, dan pembatasan panjang judul untuk mencegah gangguan kualitas indeks (*keyword stuffing* atau duplikasi berlebih). Artefak indeks (`corpus_resep_sample.jsonl` dan `doc_embeddings.npy`) dimuat secara lokal dalam mode baca tanpa mengeksekusi kode eksternal dari isi teks resep.
- **Kebersihan Repositori:** Lingkungan lokal (`.venv/`) dan cache sementara dipisahkan melalui `.gitignore` agar repositori hanya memuat kode sumber dan artefak proyek yang relevan tanpa kebocoran konfigurasi lokal.