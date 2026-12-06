# 🍲 Mini Search Engine: Resep Masakan Nusantara

Sistem Temu Kembali Informasi (*Information Retrieval*) pada korpus 3.000 dokumen resep masakan Nusantara yang membandingkan pendekatan **Lexical Retrieval (BM25)**, **Dense Semantic Retrieval** (`paraphrase-multilingual-MiniLM-L12-v2`), dan **Hybrid Retrieval** yang diperkuat dengan **Query Expansion** berbasis sinonim bahan kuliner daerah.

## Identitas Mahasiswa

* **Nama:** Ferdi Nandus Tanggulungan
* **NPM:** 24081010311
* **Nama:** Fathur Razzaq
* **NPM:** 24081010036
* **Nama:** Bisma Satrio Bimantoro
* **NPM:** 24081010298
=======
1. Ferdi Nandus Tanggulungan (24081010311)
2. Fathur Razzaq (24081010036)
3. Bisma Satrio Bimantoro (24081010298)

* **Program Studi:** Informatika — Fakultas Ilmu Komputer (Fasilkom), UPN "Veteran" Jawa Timur
* **Mata Kuliah:** Information Retrieval (Evaluasi Akhir Semester)

## Struktur Proyek
```text
nusantara-recipe-ir/
├── data/
│   ├── corpus_resep_sample.jsonl   # Korpus 3.000 dokumen resep Nusantara
│   └── doc_embeddings.npy          # Vektor embedding dokumen (3000 x 384)
├── app.py                          # Antarmuka web interaktif berbasis Streamlit
├── preprocess.py                   # Tokenisasi & Query Expansion sinonim kuliner
├── retrieval.py                    # Implementasi BM25, Dense, dan Hybrid Retrieval
├── evaluate.py                     # Perhitungan metrik evaluasi (DCG, nDCG, MRR, MAP)
├── requirements.txt                # Daftar pustaka Python yang dibutuhkan
└── README.md                       # Dokumentasi proyek
```
## Sumber Data, Privasi, dan Panduan Antarmuka

- **Dataset & Lisensi:** Korpus bersumber dari `Sultannn/id_recipe` di Hugging Face (lisensi MIT), dengan sampel deterministik 3.000 dokumen (`RANDOM_SEED = 42`).
- **Privasi & Keamanan (UU PDP):** Sistem hanya mengindeks dan menampilkan konten resep dengan ID anonim (`REC_xxxx`) tanpa mengumpulkan data pribadi sensitif maupun profil pengguna, serta memproses kueri input secara aman.
- **Menjalankan Antarmuka:** Jalankan `python -m streamlit run app.py` dari folder repositori lalu buka `http://localhost:8501` untuk menguji metode pencarian, bobot `alpha`, `Query Expansion`, dan `Top-K`.