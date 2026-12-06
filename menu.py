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
    pass

def tampilkan_aturan_bermain() -> None:
    pass

