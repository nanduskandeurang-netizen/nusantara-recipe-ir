import time
import numpy as np
import pandas as pd
from preprocess import RANDOM_SEED, expand_query
from retrieval import bangun_indeks_bm25, cari_bm25, cari_dense, cari_hybrid
from sentence_transformers import SentenceTransformer
import streamlit as st

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


@st.cache_resource
def load_system(
    corpus_path="data/corpus_resep_sample.jsonl",
    emb_path="data/doc_embeddings.npy",
):
  df = pd.read_json(corpus_path, lines=True)
  bm25 = bangun_indeks_bm25(df)
  doc_embeddings = np.load(emb_path)
  embed_model = SentenceTransformer(MODEL_NAME)
  return df, bm25, doc_embeddings, embed_model


st.set_page_config(
    page_title="Pencarian Resep Masakan Nusantara", page_icon="🍲", layout="wide"
)
st.title("🍲 Mini Search Engine: Resep Masakan Nusantara")
st.caption(
    "Perbandingan Baseline Leksikal (BM25), Dense Retrieval, dan Hybrid"
    " Retrieval dengan Query Expansion"
)

df, bm25, doc_embeddings, embed_model = load_system()

with st.sidebar:
  st.header("Pengaturan Pencarian")
  metode = st.selectbox("Metode Retrieval", ["Hybrid", "BM25", "Dense"])
  pakai_exp = st.checkbox("Aktifkan Query Expansion", value=True)
  alpha = st.slider(
      "Bobot Dense (alpha) pada Hybrid",
      min_value=0.0,
      max_value=1.0,
      value=0.5,
      step=0.1,
  )
  top_k = st.slider(
      "Jumlah Hasil (Top-K)", min_value=1, max_value=10, value=5
  )
  st.markdown("---")
  st.write(f"Total korpus: **{len(df)}** resep")
  st.write(f"Random seed: **{RANDOM_SEED}**")

query = st.text_input(
    "Masukkan kueri resep / bahan / istilah daerah:",
    value="resep gulai tongkol pakai laos",
)

if st.button("Cari Resep", type="primary") or query:
  q_eff = expand_query(query) if pakai_exp else query
  if pakai_exp and q_eff != query.lower().strip():
    st.info(f"**Query Expansion:** `{q_eff}`")

  t0 = time.perf_counter()
  if metode == "BM25":
    hasil = cari_bm25(df, bm25, query, top_k=top_k, pakai_expansion=pakai_exp)
  elif metode == "Dense":
    hasil = cari_dense(df, doc_embeddings, embed_model, query, top_k=top_k)
  else:
    hasil = cari_hybrid(
        df,
        bm25,
        doc_embeddings,
        embed_model,
        query,
        top_k=top_k,
        alpha=alpha,
        pakai_expansion=pakai_exp,
    )
  elapsed_ms = (time.perf_counter() - t0) * 1000

  st.success(
      f"Menampilkan Top-{top_k} hasil menggunakan **{metode}** dalam"
      f" **{elapsed_ms:.2f} ms**"
  )

  for rank, item in enumerate(hasil, start=1):
    row = df.loc[item["idx"]]
    with st.container(border=True):
      col1, col2 = st.columns([4, 1])
      with col1:
        st.subheader(f"#{rank} — {row['judul']}")
        st.caption(f"ID Dokumen: `{row['doc_id']}`")
      with col2:
        st.metric("Skor", f"{item['score']:.4f}")
      with st.expander("Lihat Detail Resep"):
        st.text(row["teks_raw"])