import numpy as np
from preprocess import expand_query, tokenize
from rank_bm25 import BM25Okapi


def min_max_norm(arr: np.ndarray) -> np.ndarray:
  rng = arr.max() - arr.min()
  return np.zeros_like(arr) if rng == 0 else (arr - arr.min()) / rng


def bangun_indeks_bm25(df) -> BM25Okapi:
  dokumen_teks = (
      df["judul"] + " " + df["judul"] + " " + df["teks_bersih"]
  ).tolist()
  tokenized_corpus = [tokenize(doc) for doc in dokumen_teks]
  return BM25Okapi(tokenized_corpus)


def cari_bm25(
    df, bm25: BM25Okapi, query: str, top_k: int = 5, pakai_expansion: bool = False
):
  q_eff = expand_query(query) if pakai_expansion else query
  scores = bm25.get_scores(tokenize(q_eff))
  top_idx = np.argsort(scores)[::-1][:top_k]
  return [
      {
          "doc_id": df.loc[i, "doc_id"],
          "judul": df.loc[i, "judul"],
          "score": round(float(scores[i]), 4),
          "idx": int(i),
      }
      for i in top_idx
  ]


def cari_dense(
    df, doc_embeddings: np.ndarray, embed_model, query: str, top_k: int = 5
):
  q_emb = embed_model.encode([query], normalize_embeddings=True)
  scores = np.dot(doc_embeddings, q_emb.T).flatten()
  top_idx = np.argsort(scores)[::-1][:top_k]
  return [
      {
          "doc_id": df.loc[i, "doc_id"],
          "judul": df.loc[i, "judul"],
          "score": round(float(scores[i]), 4),
          "idx": int(i),
      }
      for i in top_idx
  ]


def cari_hybrid(
    df,
    bm25: BM25Okapi,
    doc_embeddings: np.ndarray,
    embed_model,
    query: str,
    top_k: int = 5,
    alpha: float = 0.5,
    pakai_expansion: bool = True,
):
  q_eff = expand_query(query) if pakai_expansion else query
  bm25_scores = bm25.get_scores(tokenize(q_eff))
  q_emb = embed_model.encode([query], normalize_embeddings=True)
  dense_scores = np.dot(doc_embeddings, q_emb.T).flatten()

  combined = alpha * min_max_norm(dense_scores) + (1.0 - alpha) * min_max_norm(
      bm25_scores
  )
  top_idx = np.argsort(combined)[::-1][:top_k]
  return [
      {
          "doc_id": df.loc[i, "doc_id"],
          "judul": df.loc[i, "judul"],
          "score": round(float(combined[i]), 4),
          "idx": int(i),
      }
      for i in top_idx
  ]