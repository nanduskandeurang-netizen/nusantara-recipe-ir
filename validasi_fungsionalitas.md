# Catatan Validasi Fungsionalitas Antarmuka Pencarian

## 1. Informasi Lingkungan Pengujian
- **Aplikasi:** `app.py` (Streamlit Mini Search Engine: Resep Masakan Nusantara)
- **URL Lokal:** `http://localhost:8501`
- **Korpus & Artefak:** `data/corpus_resep_sample.jsonl` (`3.000` dokumen, `RANDOM_SEED = 42`) dan `data/doc_embeddings.npy` (`3000 x 384`)
- **Model Embedding:** `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`

---

## 2. Hasil Pengujian Kontrol & Fungsionalitas Antarmuka

| No | Skenario Uji | Input / Konfigurasi | Perilaku yang Diharapkan | Hasil Aktual | Status |
|---|---|---|---|---|---|
| 1 | Pemuatan awal antarmuka & sidebar | Jalankan `streamlit run app.py` | Halaman terbuka tanpa *error*, sidebar menampilkan `Total korpus: 3000 resep` dan `Random seed: 42` | Halaman termuat normal, informasi korpus dan seed tampil sesuai | Valid |
| 2 | Pencarian mode `Hybrid` + `Query Expansion` | Kueri: `"resep gulai tongkol pakai laos"`, `alpha = 0.50`, `Top-K = 5` | Kotak `Query Expansion` menampilkan perluasan sinonim (`lengkuas`, `ikan`, `cakalang`, `kare`, `kari`), menampilkan waktu eksekusi (`ms`) dan daftar peringkat Top-5 | Peringkat #1 menampilkan `Gulai Ikan Tongkol` (`REC_2284`, skor `0.7511`) beserta kotak informasi ekspansi kueri | Valid |
| 3 | Perbandingan metode retrieval (`BM25`, `Dense`, `Hybrid`) | Kueri sama dengan mengganti opsi *dropdown* `Metode Retrieval` | Urutan dan nilai skor berubah sesuai karakteristik metode leksikal, semantik, maupun gabungan | Masing-masing metode menghasilkan perangkingan dan metrik waktu eksekusi yang sesuai | Valid |
| 4 | Toggle `Aktifkan Query Expansion` (`ON` vs `OFF`) | Centang dan hapus centang opsi `Aktifkan Query Expansion` | Saat `OFF`, pencarian memakai kueri asli tanpa penambahan sinonim dan kotak `Query Expansion` tidak muncul | Perilaku sesuai; kotak ekspansi hanya muncul saat fitur aktif dan menemukan sinonim pada kamus | Valid |
| 5 | Pengaturan bobot `alpha` dan `Top-K` | Ubah nilai *slider* `alpha` (`0.00–1.00`) dan `Top-K` | Jumlah kartu hasil mengikuti nilai `Top-K` dan skor gabungan `Hybrid` menyesuaikan proporsi `alpha` | Jumlah hasil dan perhitungan skor akhir berubah sesuai pengaturan *slider* | Valid |
| 6 | Tampilan detail resep (`Expander`) | Klik `Lihat Detail Resep` pada salah satu kartu hasil | Panel terbuka menampilkan teks lengkap resep (`teks_raw`) beserta judul, ID dokumen (`REC_xxxx`), dan skor | Detail bahan dan langkah memasak `Gulai Ikan Tongkol` tampil utuh dan terbaca jelas | Valid |
| 7 | Penanganan kueri kosong / spasi | Klik `Cari Resep` tanpa mengisi teks kueri | Sistem tidak mengalami *crash* atau *traceback* | Antarmuka tetap stabil tanpa *error* | Valid |

---

## 3. Catatan Observasi Teknis
1. **Responsivitas:** Waktu eksekusi pencarian daring pada antarmuka berada di kisaran ~200 ms untuk mode `Hybrid` (sejalan dengan rata-rata evaluasi luring sebesar `202,80 ms`), sehingga cukup responsif untuk penggunaan interaktif.
2. **Transparansi Ekspansi Kueri:** Penampilan kotak `Query Expansion` membantu pengguna memahami istilah sinonim daerah yang ditambahkan ke dalam proses pencocokan leksikal.
3. **Konsistensi Tampilan:** Saat berpindah metode pada *sidebar*, pastikan tombol `Cari Resep` dijalankan kembali agar status hasil pencarian di panel utama selalu sinkron dengan opsi metode yang aktif.