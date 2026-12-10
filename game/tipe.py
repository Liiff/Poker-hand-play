"""Alias tipe yang dipakai bersama oleh semua modul game/ dan main.py. """

 
Kartu = tuple[int, str]                  # (nilai, suit), contoh (14, "♠") untuk A♠. Nilai 2-14.
KartuPribadi = list[Kartu]               # 2 kartu pribadi milik satu peserta (Player atau CPU)
KartuKomunitas = list[Kartu]             # 3 kartu yang dipegang bandar (terlihat semua), dipakai bersama
Hand = list[Kartu]                       # 5 kartu yang dinilai (pribadi + komunitas)
Dek = list[Kartu]                        # sisa kartu yang belum dibagi
HasilEvaluasi = tuple[int, list[int]]    # (ranking 0-4, [nilai pembanding])
Pemenang = str                           # "pemain", "cpu", "seri"
