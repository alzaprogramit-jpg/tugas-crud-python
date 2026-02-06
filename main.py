print("===Menu===")
data = []


def tambah_data():
    print("Tambah Data")
    nama = input("Nama: ")
    kelas = input("Kelas: ")

    siswa = {
        "nama": nama,
        "kelas": kelas
    }
    data.append(siswa)
    print("berhasil ditambahkan.")


def tampil_data():
    siswa = tambah_data
    print(" Daftar Siswa")
    print("Data:", siswa["nama"], siswa["kelas"])
    
def ubah_data():
    print("ubah data")
    ubah = input("ganti nama: ")
    print("berhasil di ubah")



def menu():
    while True:
        print("MENU")
        print("1. Tambah data")
        print("2. Tampilkan data")
        print("3. Ubah data")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            tampil_data()
        elif pilihan == "3":
            ubah_data()
        elif pilihan == "0":
            print("Terima kasih, program selesai.")
  
if __name__ == "__main__":
    menu()