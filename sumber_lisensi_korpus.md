# Penelusuran Sumber & Lisensi Korpus

## 1. Sumber Dataset
- **Dataset:** `Sultannn/id_recipe` (Hugging Face).
- **Domain:** Resep masakan Indonesia.
- **Format Penyimpanan Lokal:** `data/corpus_resep_sample.jsonl` beserta representasi vektor dokumen pada `data/doc_embeddings.npy`.

## 2. Lisensi & Ketentuan Penggunaan
- **Lisensi:** MIT License.
- **Kewajiban Atribusi:** Menyertakan informasi sumber dataset, pemberitahuan hak cipta, serta ketentuan lisensi MIT sesuai sumber aslinya.
- **Ruang Lingkup Penggunaan:** Digunakan untuk keperluan pengembangan, pengujian, dan dokumentasi proyek *Information Retrieval* (*BM25*, *Dense*, *Hybrid*, dan *Query Expansion*).

## 3. Reproduksibilitas Sampel
- **Deterministic Sampling:** Menggunakan `RANDOM_SEED = 42` pada `preprocess.py` dan ditampilkan pada antarmuka `app.py` agar pengambilan sampel bersifat konsisten saat dijalankan ulang.
- **Ukuran Sampel:** Mengacu pada sampel korpus proyek (`3.000` dokumen, sesuai konfigurasi data proyek).

## 4. Anonimisasi & Kebersihan Data
- Setiap entri dokumen direpresentasikan dengan ID anonim berformat `REC_xxxx`, judul (`judul`), dan isi teks resep (`teks_raw`).
- Korpus berfokus pada konten resep kuliner dan tidak menyimpan data identitas pribadi pengguna.