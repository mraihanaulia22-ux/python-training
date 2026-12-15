import numpy as np

def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    return float(np.dot(vec_a, vec_b) / (np.linalg.norm(vec_a) * np.linalg.norm(vec_b)))

def cari_dokumen(query_vec: np.ndarray, docs: dict[str, np.ndarray],
threshold: float = 0.6)-> str:
    best_doc = ""
    best_score = -1.0

    for nama_doc, doc_vec in docs.items():
        
        score = cosine_similarity(query_vec, doc_vec)
        print(f" - {nama_doc}: {score:.2f}")
        if score > best_score:
            best_score = score
            best_doc = nama_doc
        

    if best_score < threshold:
        return f"DITOLAK (Skor Tertinggi {best_score:.2f} < {threshold}):Informasi tidak ada di dokumen"
    return f"Terpilih: {best_doc} (Skor: {best_score:.2f})"
 
if __name__ == "__main__":
    docs = {
        "SOP_Refund_Barang": np.array([0.95, 0.10, 0.00, 0.05]),
        "SOP_Jam_Operasional": np.array([0.05, 0.95, 0.00, 0.10]),
        "Resep_Nasi_Goreng": np.array([0.00, 0.05, 0.98, 0.00]),
}

    query_relevan = np.array([0.90, 0.15, 0.00, 0.05])


    query_ngawur = np.array([0.05, 0.05, 0.05, 0.10])

    print("=== Tes Query 1 (Relevan) ===")
    print(cari_dokumen(query_relevan, docs))
    print("\n=== Tes Query 2 (Yang Nguawur) ===")
    print(cari_dokumen(query_ngawur, docs))
