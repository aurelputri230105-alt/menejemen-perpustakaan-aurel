import json
from pathlib import Path

DATA_FILE = Path("data_buku.json")


def muat_buku():
    """Membaca data buku dari file JSON."""
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("Peringatan: data buku rusak. Memulai dengan data kosong.")
    return [
        {"id": 1, "judul": "Laskar Pelangi", "penulis": "Andrea Hirata", "stok": 3, "dipinjam": 0},
        {"id": 2, "judul": "Bumi", "penulis": "Tere Liye", "stok": 2, "dipinjam": 0},
    ]


def simpan_buku(daftar_buku):
    """Menyimpan data buku agar tidak hilang saat program ditutup."""
    DATA_FILE.write_text(
        json.dumps(daftar_buku, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )


def tampilkan_buku(daftar_buku):
    print("\n========== DAFTAR BUKU ==========")
    if not daftar_buku:
        print("Belum ada data buku.")
        return

    for buku in daftar_buku:
        tersedia = buku["stok"] - buku["dipinjam"]
        print(
            f'ID: {buku["id"]} | {buku["judul"]} | '
            f'Penulis: {buku["penulis"]} | '
            f'Tersedia: {tersedia} | Dipinjam: {buku["dipinjam"]}'
        )


def tambah_buku(daftar_buku):
    print("\n========== TAMBAH BUKU ==========")
    judul = input("Judul buku   : ").strip()
    penulis = input("Nama penulis : ").strip()

    if not judul or not penulis:
        print("Judul dan nama penulis tidak boleh kosong.")
        return

    try:
        stok = int(input("Jumlah stok  : "))
        if stok < 1:
            print("Stok minimal 1.")
            return
    except ValueError:
        print("Jumlah stok harus berupa angka.")
        return

    id_baru = max((b["id"] for b in daftar_buku), default=0) + 1
    daftar_buku.append({
        "id": id_baru,
        "judul": judul,
        "penulis": penulis,
        "stok": stok,
        "dipinjam": 0
    })
    simpan_buku(daftar_buku)
    print("Buku berhasil ditambahkan.")


def cari_buku(daftar_buku):
    kata_kunci = input("Masukkan judul atau penulis: ").strip().lower()
    hasil = [
        buku for buku in daftar_buku
        if kata_kunci in buku["judul"].lower()
        or kata_kunci in buku["penulis"].lower()
    ]

    print("\n========== HASIL PENCARIAN ==========")
    if not hasil:
        print("Buku tidak ditemukan.")
    else:
        tampilkan_buku(hasil)


def pinjam_buku(daftar_buku):
    tampilkan_buku(daftar_buku)
    try:
        id_buku = int(input("\nMasukkan ID buku yang dipinjam: "))
    except ValueError:
        print("ID harus berupa angka.")
        return

    for buku in daftar_buku:
        if buku["id"] == id_buku:
            if buku["stok"] - buku["dipinjam"] <= 0:
                print("Maaf, stok buku sedang habis dipinjam.")
            else:
                buku["dipinjam"] += 1
                simpan_buku(daftar_buku)
                print(f'Buku "{buku["judul"]}" berhasil dipinjam.')
            return

    print("ID buku tidak ditemukan.")


def kembalikan_buku(daftar_buku):
    try:
        id_buku = int(input("Masukkan ID buku yang dikembalikan: "))
    except ValueError:
        print("ID harus berupa angka.")
        return

    for buku in daftar_buku:
        if buku["id"] == id_buku:
            if buku["dipinjam"] == 0:
                print("Buku ini tidak tercatat sedang dipinjam.")
            else:
                buku["dipinjam"] -= 1
                simpan_buku(daftar_buku)
                print(f'Buku "{buku["judul"]}" berhasil dikembalikan.')
            return

    print("ID buku tidak ditemukan.")


def hapus_buku(daftar_buku):
    tampilkan_buku(daftar_buku)
    try:
        id_buku = int(input("\nMasukkan ID buku yang akan dihapus: "))
    except ValueError:
        print("ID harus berupa angka.")
        return

    for buku in daftar_buku:
        if buku["id"] == id_buku:
            if buku["dipinjam"] > 0:
                print("Buku tidak bisa dihapus karena masih dipinjam.")
                return
            daftar_buku.remove(buku)
            simpan_buku(daftar_buku)
            print("Buku berhasil dihapus.")
            return

    print("ID buku tidak ditemukan.")


def menu():
    daftar_buku = muat_buku()

    while True:
        print("\n" + "=" * 42)
        print("     SISTEM MANAJEMEN PERPUSTAKAAN")
        print("=" * 42)
        print("1. Lihat daftar buku")
        print("2. Tambah buku")
        print("3. Cari buku")
        print("4. Pinjam buku")
        print("5. Kembalikan buku")
        print("6. Hapus buku")
        print("0. Keluar")

        pilihan = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            tampilkan_buku(daftar_buku)
        elif pilihan == "2":
            tambah_buku(daftar_buku)
        elif pilihan == "3":
            cari_buku(daftar_buku)
        elif pilihan == "4":
            pinjam_buku(daftar_buku)
        elif pilihan == "5":
            kembalikan_buku(daftar_buku)
        elif pilihan == "6":
            hapus_buku(daftar_buku)
        elif pilihan == "0":
            print("Terima kasih telah menggunakan Sistem Perpustakaan.")
            break
        else:
            print("Pilihan tidak tersedia. Silakan pilih 0 sampai 6.")


if __name__ == "__main__":
    menu()
