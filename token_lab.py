import tiktoken

enc = tiktoken.get_encoding("o200k_base")

def analisis_teks(label: str, teks: str):
    tokens = enc.encode(teks)
    pecahan = [enc.decode([t]) for t in tokens]
    print(f"=== {label} ===")
    print("Jumlah karakter:", len(teks))
    print("Jumlah token:", len(tokens))
    print("Pecahan teks:", pecahan)


def cek_context_window(teks:str, max_tokens: int = 20) -> bool:
    tokens = enc.encode(teks)
    return len(tokens) <= max_tokens


if __name__ == "__main__":
    teks_en = "How do I return a damaged product and get a refund?"
    teks_id = "Bagaimana cara mengembalikan produk yang rusak dan mendapatkan pengembalian dana?"

    analisis_teks("English", teks_en)
    analisis_teks("Indonesia", teks_id)

    print("Load English (<=20)", cek_context_window(teks_en))
    print("Muat Indonesia (<=20)", cek_context_window(teks_id))



   