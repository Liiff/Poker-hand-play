"""Evaluasi hand: mengenali kombo dan menghasilkan nilai yang bisa dibandingkan.

Aturan modul ini:
- TIDAK boleh memakai print atau input.
- Hasil evaluasi_hand berupa tuple (ranking, [nilai_pembanding]) sehingga dua hasil
  bisa dibandingkan langsung dengan > dan ==. Lihat docs/GAME_DESIGN.md bagian 4.

Ranking: 9 Royal Flush, 8 Straight Flush, 7 Four of a Kind, 6 Full House,
5 Flush, 4 Straight, 3 Three of a Kind, 2 Two Pair, 1 One Pair, 0 High Card.
"""

from game.tipe import Hand, HasilPenilaian


def kelompokkan_nilai_kartu(hand: Hand) -> tuple[list[int], list[int]]:
    """Hitung kemunculan tiap nilai kartu, urut dari kelompok terpenting.

    Kelompok diurutkan berdasarkan (jumlah, nilai) dari besar ke kecil.

    Args:
        hand: 5 kartu.

    Returns:
        Tuple (pola, urut). pola = jumlah kemunculan tiap kelompok, urut = nilai
        tiap kelompok dengan urutan yang sama.
        Contoh hand 9 9 A K 5 -> ([2, 1, 1, 1], [9, 14, 13, 5]).
    """
    raise NotImplementedError("hitung_kelompok belum dikerjakan")


def cek_flush(hand: Hand) -> bool:
    """Cek apakah kelima kartu memiliki suit yang sama.

    Returns:
        True jika semua suit sama, selain itu False.
    """
    raise NotImplementedError("cek_flush belum dikerjakan")


def cek_straight(hand: Hand) -> int | None:
    """Cek apakah kelima kartu berurutan.

    Aturan: A-2-3-4-5 sah dan dihitung Straight terendah (tertinggi = 5).
    Urutan tidak boleh memutar (Q-K-A-2-3 BUKAN straight).

    Returns:
        Nilai kartu tertinggi dari straight (10-J-Q-K-A -> 14, A-2-3-4-5 -> 5),
        atau None jika bukan straight.
    """
    raise NotImplementedError("cek_straight belum dikerjakan")


def evaluasi_hand(hand: Hand) -> HasilPenilaian:
    """Tentukan ranking hand dan nilai pembandingnya.

    Merangkai hitung_kelompok, cek_flush, dan cek_straight.

    Args:
        hand: 5 kartu.

    Returns:
        (ranking, [nilai_pembanding]) sesuai tabel di docs/GAME_DESIGN.md bagian 4.
        Contoh 9 9 A K 5 -> (1, [9, 14, 13, 5]).
    """
    raise NotImplementedError("evaluasi_hand belum dikerjakan")


def dapatkan_nama_kombo(ranking: int) -> str:
    """Ubah ranking menjadi teks untuk ditampilkan.

    Args:
        ranking: Angka 0-9.

    Returns:
        Nama kombo, contoh 1 -> "One Pair", 9 -> "Royal Flush".
    """
    raise NotImplementedError("nama_kombo belum dikerjakan")
