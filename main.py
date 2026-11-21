"""Game poker hand play sederhana: Player vs CPU, dengan 3 kartu komunitas.

Aturan:
- Bandar memegang 3 kartu komunitas (terlihat semua) dan tidak ikut bertanding.
  Player dan CPU masing-masing mendapat 2 kartu pribadi.
- Hand yang dinilai = 2 kartu pribadi + 3 kartu komunitas.
- Player memilih Stand (tidak menukar) atau Exchange (tukar kartu pribadi dengan dek).
- Ranking: High Card, Pair, Two Pair, Three of a Kind, Straight, Flush.

Semua print dan input ada di file ini. Logika game ada di paket game/.
Jalankan dengan:  python main.py
"""

from game.dealer import tukar_kartu, tukar_kartu_cpu
from game.deck import bagi_kartu, buat_dek, kocok_dek
from game.evaluator import dapatkan_nama_kombo, evaluasi_hand
from game.rounds import bandingkan_hand, cek_game_selesai, pemenang_akhir, perbarui_skor

JUMLAH_KOMUNITAS = 3   # kartu komunitas yang dipegang bandar
JUMLAH_PRIBADI = 2     # kartu pribadi tiap pemain
POIN_MENANG = 2        # poin yang membuat seseorang menang
MAKS_RONDE = 3         # jumlah ronde maksimal

NAMA_NILAI = {11: "J", 12: "Q", 13: "K", 14: "A"}
GARIS = "=" * 44


# ---------- tampilan kartu ----------
def format_kartu(kartu):
    """(14, '♠') -> 'A♠'"""
    # TODO
    raise NotImplementedError


def format_kartu_list(daftar):
    """Daftar kartu -> 'A♠  K♥  9♦'"""
    # TODO
    raise NotImplementedError


def format_bernomor(daftar):
    """Daftar kartu -> '[1] A♠  [2] K♥' supaya pemain tahu nomor yang harus diketik."""
    # TODO
    raise NotImplementedError


def nama_kombo_hand(pribadi, komunitas):
    """Nama kombo dari 2 kartu pribadi + 3 kartu komunitas, contoh 'Pair'."""
    # TODO
    raise NotImplementedError


# ---------- input pemain ----------
def minta_menu(judul, opsi):
    """Tampilkan menu bernomor, ulangi sampai input valid.

    Args:
        judul: Teks judul menu.
        opsi: List teks pilihan, ditampilkan sebagai 1., 2., dst.

    Returns:
        Nomor pilihan (mulai dari 1).
    """
    # TODO
    raise NotImplementedError


# ---------- giliran ----------
def giliran_pemain(pribadi, komunitas, dek):
    """Pemain memilih Stand atau Exchange. Mengembalikan (pribadi_baru, dek_sisa).

    Alur menu (pakai minta_menu):
    1. Pilih aksi: 1. Stand, 2. Exchange.
    2. Jika Exchange: 1. Tukar kartu 1 (A♠), 2. Tukar kartu 2 (7♦),
       3. Tukar keduanya, 4. Kembali (ulang ke langkah 1).
    Setelah tukar, tampilkan kartu lama -> baru dan kombo saat ini.
    """
    # TODO
    raise NotImplementedError


def giliran_cpu(pribadi, komunitas, dek):
    """CPU menukar otomatis. Mengembalikan (pribadi_baru, dek_sisa).

    Tampilkan apakah CPU Stand atau Exchange (beserta jumlah kartu yang ditukar).
    """
    # TODO
    raise NotImplementedError


# ---------- satu ronde dan satu game ----------
def mainkan_ronde(nomor):
    """Mainkan satu ronde penuh. Mengembalikan 'pemain', 'cpu', atau 'seri'.

    Alur:
    1. Kocok dek, bagi 3 kartu komunitas, 2 kartu pribadi pemain, 2 kartu pribadi CPU.
    2. Tampilkan kartu bandar, kartu pribadi pemain (bernomor), kartu CPU disembunyikan [?].
    3. giliran_pemain, lalu giliran_cpu.
    4. Evaluasi kedua hand, tampilkan adu hand, tentukan pemenang ronde.
    """
    # TODO
    raise NotImplementedError


def mainkan_game():
    """Mainkan satu game sampai selesai.

    Tampilkan judul dan aturan singkat, ulangi ronde sampai cek_game_selesai,
    perbarui skor tiap ronde, lalu tampilkan pemenang akhir.
    """
    # TODO
    raise NotImplementedError


def main():
    """Loop utama: mainkan game, tanya 'Main lagi? (y/n)'. Tangani Ctrl+C / EOF dengan rapi."""
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    main()
