import json
import sys

from core import analisis_tiket

TIDAK = "Tidak Diketahui"


def cek_u1(h):
    return (
        "brownies" in h["nama_produk"].lower()
        and "3" in str(h["jumlah"])
        and "toddopuli" in h["alamat_pengiriman"].lower()
        and "manis" in h["catatan_pesanan"].lower()
    )


def cek_u2(h):
    return (
        "donat" in h["nama_produk"].lower()
        and "lusin" in str(h["jumlah"]).lower()
        and h["alamat_pengiriman"] == TIDAK
        and h["catatan_pesanan"] == TIDAK
    )


def cek_u3(h):
    return all(h[k] == TIDAK for k in h)


KASUS = [
    (
        "U1 (Normal)",
        "Kak mau pesan brownies almond 3 box, kirim ke Jl. Toddopuli Raya No. 14, catatannya jangan terlalu manis ya",
        cek_u1,
    ),
    ("U2 (Parsial)", "Min, saya ambil donat kentang 2 lusin ya", cek_u2),
    ("U3 (Ekstrem)", "Pesannya gimana?", cek_u3),
]

gagal = 0
for nama, pesan, cek in KASUS:
    print(f"=== {nama} ===")
    print(f"Input : {pesan}")
    try:
        hasil = analisis_tiket(pesan)
    except RuntimeError as err:
        print(f"Gagal memanggil API: {err}\n")
        gagal += 1
        continue
    print(json.dumps(hasil, indent=2, ensure_ascii=False))
    lulus = cek(hasil)
    print("Status:", "LULUS" if lulus else "GAGAL (hasil tidak sesuai harapan)", "\n")
    if not lulus:
        gagal += 1

print(f"Ringkasan: {len(KASUS) - gagal}/{len(KASUS)} skenario lulus")
sys.exit(1 if gagal else 0)
