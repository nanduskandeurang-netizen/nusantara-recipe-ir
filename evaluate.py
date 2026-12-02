import numpy as np
import pandas as pd


def dcg_at_k(rels, k: int) -> float:
  rels = np.asarray(rels[:k], dtype=float)
  if rels.size == 0:
    return 0.0
  gains = (2.0**rels) - 1.0
  discounts = np.log2(np.arange(2, rels.size + 2))
  return float(np.sum(gains / discounts))


def ndcg_at_k(rels, k: int = 5) -> float:
  ideal = sorted(rels, reverse=True)
  idcg = dcg_at_k(ideal, k)
  return 0.0 if idcg == 0 else dcg_at_k(rels, k) / idcg


def mrr_at_k(rels, k: int = 5) -> float:
  for rank, r in enumerate(rels[:k], start=1):
    if r >= 1:
      return 1.0 / rank
  return 0.0


def map_at_k(rels, k: int = 5) -> float:
  rels_k = rels[:k]
  num_rel = sum(1 for r in rels_k if r >= 1)
  if num_rel == 0:
    return 0.0
  precisions = []
  rel_found = 0
  for rank, r in enumerate(rels_k, start=1):
    if r >= 1:
      rel_found += 1
      precisions.append(rel_found / rank)
  return float(sum(precisions) / num_rel)


def muat_relevance_map(labeled_csv_path: str) -> dict[tuple[str, str], int]:
  rel_df = pd.read_csv(labeled_csv_path)
  rel_df["relevansi"] = (
      pd.to_numeric(rel_df["relevansi"], errors="coerce").fillna(0).astype(int)
  )
  return {
      (row["qid"], row["doc_id"]): int(row["relevansi"])
      for _, row in rel_df.iterrows()
  }