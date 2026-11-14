"""Aturan ronde dan skor.

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- Hasil ronde selalu salah satu dari "pemain", "bandar", atau "seri".
"""

from game.tipe import Pemenang, HasilPenilaian


def bandingkan_hand(hasil_pemain: HasilPenilaian, hasil_bandar: HasilPenilaian) -> Pemenang:
    """Bandingkan dua hasil evaluasi hand.

    Args:
        hasil_pemain: Hasil evaluasi_hand milik pemain.
        hasil_bandar: Hasil evaluasi_hand milik bandar.

    Returns:
        "pemain" jika hand pemain lebih tinggi, "bandar" jika hand bandar lebih
        tinggi, "seri" jika keduanya sama persis.
    """
    raise NotImplementedError("bandingkan belum dikerjakan")


def perbarui_skor(skor_pemain: int, skor_bandar: int, hasil: Pemenang) -> tuple[int, int]:
    """Tambah 1 poin untuk pemenang ronde. Seri tidak menambah skor siapa pun.

    Returns:
        Tuple (skor_pemain_baru, skor_bandar_baru).
    """
    raise NotImplementedError("update_skor belum dikerjakan")


def cek_game_selesai(skor_pemain: int, skor_bandar: int, ronde: int) -> bool:
    """Cek apakah game sudah berakhir.

    Args:
        skor_pemain: Skor pemain saat ini.
        skor_bandar: Skor bandar saat ini.
        ronde: Jumlah ronde yang SUDAH dimainkan.

    Returns:
        True jika ada yang mencapai 2 poin, atau 3 ronde sudah dimainkan.
    """
    raise NotImplementedError("game_selesai belum dikerjakan")


def pemenang_akhir(skor_pemain: int, skor_bandar: int) -> Pemenang:
    """Tentukan pemenang akhir dari skor.

    Returns:
        "pemain" jika skor pemain lebih banyak, "bandar" jika skor bandar lebih
        banyak, "seri" jika skor sama.
    """
    raise NotImplementedError("pemenang_akhir belum dikerjakan")
