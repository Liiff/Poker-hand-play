"""Aturan ronde dan skor.

Aturan modul ini:
TIDAK boleh memakai print atau input.
Hasil ronde selalu salah satu dari "pemain", "cpu", atau "seri".
"""

from game.tipe import HasilEvaluasi, Pemenang

MAKS_RONDE = 3


def bandingkan_hand(evaluasi_pemain: HasilEvaluasi, evaluasi_cpu: HasilEvaluasi) -> Pemenang:
    """Bandingkan dua hasil evaluasi. Return 'pemain', 'cpu', atau 'seri'."""

    if evaluasi_pemain > evaluasi_cpu:
        return "pemain"
    if evaluasi_cpu > evaluasi_pemain:
        return "cpu"
    return "seri"


def perbarui_skor(skor_pemain: int, skor_cpu: int, pemenang_ronde: Pemenang) -> tuple[int, int]:
    """Tambah 1 poin untuk pemenang ronde. Seri tidak menambah skor."""

    if pemenang_ronde == "pemain":
        return skor_pemain + 1, skor_cpu
    if pemenang_ronde == "cpu":
        return skor_pemain, skor_cpu + 1
    return skor_pemain, skor_cpu


def cek_game_selesai(skor_pemain: int, skor_cpu: int, ronde_dimainkan: int) -> bool:
    """True jika ada yang mencapai 2 poin atau 3 ronde sudah dimainkan."""

    return skor_pemain >= 2 or skor_cpu >= 2 or ronde_dimainkan >= MAKS_RONDE


def pemenang_akhir(skor_pemain: int, skor_cpu: int) -> Pemenang:
    """Tentukan pemenang game dari skor: 'pemain', 'cpu', atau 'seri'."""

    if skor_pemain > skor_cpu:
        return "pemain"
    if skor_cpu > skor_pemain:
        return "cpu"
    return "seri"