def tampilkan_biodata() -> None:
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
    input("\nTekan enter kembali ke menu utama...")

def tampilkan_panduan_bermain() -> None:
    print("=" * 85)
    print("\t\t\tPanduan Bermain Poker Hand Play")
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
    print("   CPU akan menukar kartu yang akan ditukar otomati")
    print("")
    print("5. Lihat hasil ronde (showdown)")
    print("   Semua Kartu dibuka dan kombinasip Kedua pihak dibandingkan")
    print("   hand Terkuat memenangkan Ronde")

    input("\nTekan enter untuk kembali ke menu utama.....")
def tampilkan_aturan_bermain() -> None:
    pass
tampilkan_panduan_bermain()