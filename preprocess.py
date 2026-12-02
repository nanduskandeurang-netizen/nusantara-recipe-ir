import re

RANDOM_SEED = 42

SINONIM_KULINER = {
    "lengkuas": ["laos"],
    "bawang merah": ["red onion", "brambang"],
    "bawang putih": ["garlic", "bawang bodas"],
    "kemiri": ["buah keras"],
    "santan": ["kanil"],
    "ubi jalar": ["ketela rambat", "hui"],
    "singkong": ["ubi kayu", "ketela pohon", "bodin"],
    "daun singkong": ["daun ubi"],
    "daun kemangi": ["surawung", "lampes"],
    "kembang lawang": ["bunga lawang", "pekaa"],
    "ikan tongkol": ["tongkol", "cakalang"],
    "gulai": ["kare", "kari"],
    "ayam suwir": ["ayam disuwir"],
}


def tokenize(teks: str) -> list[str]:
  return [t for t in re.findall(r"[a-z0-9]+", str(teks).lower()) if len(t) > 1]


def expand_query(query: str) -> str:
  q_low = query.lower().strip()
  istilah_tambahan = []
  for kanonik, daftar_varian in SINONIM_KULINER.items():
    semua_kata = [kanonik] + daftar_varian
    if any(re.search(r"\b" + re.escape(k) + r"\b", q_low) for k in semua_kata):
      istilah_tambahan.extend(semua_kata)

  tokens = q_low.split() + [
      w for frasa in istilah_tambahan for w in frasa.split()
  ]
  seen, out = set(), []
  for t in tokens:
    if t not in seen:
      seen.add(t)
      out.append(t)
  return " ".join(out)