import os


def tampilkan_biodata() -> None:
    os.system('cls')
    print("=" * 85)
    print("BIODATA KELOMPOK 4".center(85))
    print("=" * 85)
    print(f"{'NIM':<15} {'Nama':<30} {'Role':<20} {'Username GitHub'}")
    print("-" * 85)

    nim = ["C030325034", "C030325026", "C030325072", "C030325077", "C030325087", "C030325100"]
    nama = ["Mukhalif Safra Aditya", "Muhammad Irfan", "Muhammad Badali Al Amin", "Muhammad Haikal Al Musyafar", "Muhammad Rayhan Noor", "Ryan Ramadhan Putra"]
    role = ["Project Manager", "Programmer", "Programmer", "Programmer", "Programmer", "Programmer"]
    github = ["Liiff", "IrfanDev27", "Ykiyuyy", "SyafarHstrs", "RynxLeseo", "ramput04"]

    for data_anggota in range(6):
        print(f"{nim[data_anggota]:<15} {nama[data_anggota]:<30} {role[data_anggota]:<20} {github[data_anggota]}")

    print("-" * 85)
    input("\nTekan enter untuk kembali ke menu utama...")
    os.system('cls')


def tampilkan_panduan_bermain() -> None:
    os.system('cls')
    print("=" * 85)
    print("\t\t\tPANDUAN BERMAIN POKER HAND PLAY")
    print("=" * 85)
    print()
    print("Berikut adalah skema permainan dari poker hand play:")
    print("1. Lihat Meja Permainan")
    print("   Bandar : 4♣️  J♦️  7♥️")
    print("   CPU    : [??] [??]")
    print("   Anda   : 6♠️  5♠️    (High Card)")
    print("   Kombinasi kartu Anda ditampilkan di samping kartu pribadi.")
    print("")
    print("2. Pilih aksi")
    print("   [1] Tetap")
    print("   [2] Tukar Kartu")
    print("")
    print("3. Jika Tukar, pilih kartunya")
    print("   [1] kartu pertama")
    print("   [2] kartu kedua")
    print("   [3] keduanya")
    print("   [0] Kembali (batal)")
    print("")
    print("4. Tunggu CPU.")
    print("   CPU akan menukar kartu yang akan ditukar secara otomatis")
    print("")
    print("5. Lihat hasil ronde (showdown)")
    print("   Semua Kartu dibuka dan kombinasi Kedua pihak dibandingkan")
    print("   hand Terkuat memenangkan Ronde")

    input("\nTekan enter untuk kembali ke menu utama...")
    os.system('cls')


def tampilkan_aturan_bermain() -> None:
    os.system('cls')
    print("=" * 85)
    print("\t\t\tATURAN BERMAIN POKER HAND PLAY (1/2)")
    print("=" * 85)
    print()

    print("1. Tujuan Permainan")
    print("     Membentuk hand 5 kartu yang lebih")
    print("     kuat daripada hand milik CPU.")
    print()

    print("2. Ketentuan Kartu")
    print("     - Bandar menyediakan 3 kartu komunitas.")
    print("     - Setiap pemain memiliki 2 kartu pribadi.")
    print("     - Kartu pribadi CPU tertutup.")
    print("     - Hand terdiri dari 2 kartu pribadi")
    print("       dan 3 kartu komunitas.")
    print()

    print("3. Ketentuan Pertukaran")
    print("     - Pertukaran hanya sekali per ronde.")
    print("     - Maksimal 2 kartu pribadi dapat ditukar.")
    print("     - Pemain boleh memilih Tetap.")
    print("     - CPU melakukan pertukaran otomatis.")
    print()

    print("4. Ketentuan Kemenangan")
    print("     - Hand terkuat memenangkan ronde.")
    print("     - Ronde seri tidak menghasilkan poin.")
    print("     - Game berakhir jika pemain atau CPU")
    print("       mencapai 2 poin, atau setelah 3 ronde.")
    print("     - Poin terbanyak menentukan pemenang.")
    print()

    input("Tekan Enter untuk lanjut...")
    os.system('cls')

    print("=" * 85)
    print("\t\t\tATURAN BERMAIN POKER HAND PLAY (2/2)")
    print("=" * 85)
    print()

    print("5. Urutan Kombinasi Kartu")
    print("     (Terkuat ke Terlemah)")
    print()
    print("     1. Flush      5 kartu dengan suit sama")
    print("     2. Straight   5 kartu berurutan")
    print("     3. Two Pair   2 pasang kartu")
    print("     4. Pair       1 pasang kartu")
    print("     5. High Card  Tidak memiliki kombinasi")
    print()

    print("6. Ketentuan Penilaian")
    print("     - Nilai kartu: 2 terendah dan A tertinggi.")
    print("     - A-2-3-4-5 juga dihitung sebagai Straight.")
    print("     - Straight Flush dihitung sebagai Flush.")
    print("     - Full House dan Four of a Kind")
    print("       dihitung sebagai Two Pair.")
    print("     - Three of a Kind dihitung sebagai Pair.")
    print("     - Jika kombinasi sama, bandingkan nilai")
    print("       pasangan, kemudian kartu tertinggi.")
    print()

    input("Tekan Enter untuk kembali ke menu utama...")
    os.system('cls')
