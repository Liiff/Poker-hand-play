"""Aturan ronde dan skor.
Aturan modul ini:
TIDAK boleh memakai print atau input.
Hasil ronde selalu salah satu dari "pemain", "cpu", atau "seri".
"""
from game.tipe import HasilPenilaian, Pemenang


def bandingkan_hand(hasil_pemain: HasilPenilaian, hasil_cpu: HasilPenilaian) -> Pemenang:
    """Bandingkan dua hasil evaluasi hand.

    Args:
        hasil_pemain: Hasil evaluasi_hand milik pemain.
        hasil_cpu: Hasil evaluasi_hand milik CPU.

    Returns:
        "pemain" jika hand pemain lebih tinggi, "cpu" jika hand CPU lebih
        tinggi, "seri" jika keduanya sama persis.
    """
    # Python membandingkan tuple secara berurutan: ranking dulu, baru list pembanding.
    if hasil_pemain > hasil_cpu:
        return "pemain"
    if hasil_cpu > hasil_pemain:
        return "cpu"
    return "seri"


def perbarui_skor(skor_pemain: int, skor_cpu: int, hasil: Pemenang) -> tuple[int, int]:
    """Tambah 1 poin untuk pemenang ronde. Seri tidak menambah skor siapa pun.

    Returns:
        Tuple (skor_pemain_baru, skor_cpu_baru).
    """
    if hasil == "pemain":
        return skor_pemain + 1, skor_cpu
    if hasil == "cpu":
        return skor_pemain, skor_cpu + 1
    return skor_pemain, skor_cpu


def cek_game_selesai(skor_pemain: int, skor_cpu: int, ronde: int) -> bool:
    """Cek apakah game sudah berakhir.

    Args:
        skor_pemain: Skor pemain saat ini.
        skor_cpu: Skor CPU saat ini.
        ronde: Jumlah ronde yang SUDAH dimainkan.

    Returns:
        True jika ada yang mencapai 2 poin, atau 3 ronde sudah dimainkan.
    """
    return skor_pemain >= 2 or skor_cpu >= 2 or ronde >= 3


def pemenang_akhir(skor_pemain: int, skor_cpu: int) -> Pemenang:
    """Tentukan pemenang akhir dari skor.

    Returns:
        "pemain" jika skor pemain lebih banyak, "cpu" jika skor CPU lebih
        banyak, "seri" jika skor sama.
    """
    if skor_pemain > skor_cpu:
        return "pemain"
    if skor_cpu > skor_pemain:
        return "cpu"
    return "seri"