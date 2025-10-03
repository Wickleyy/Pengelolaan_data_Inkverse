akun = {
    'admin': 'admin123'
}

profil = {
    'admin': {
        'nama': 'Administrator',
        'alamat': 'Kantor Pusat Inkverse',
        'no_hp': '081234567890'
    }
}

koleksi_buku = {
    'admin': ['Panduan Fungsional Python', 'Dasar-Dasar Algoritma']
}

def tampilkan_menu(menu_tuple):
    print("\n--- Menu ---")
    for i, item in enumerate(menu_tuple, 1):
        print(f"{i}. {item}")
    print("------------")

def register():
    print("\n--- Halaman Registrasi ---")
    while True:
        username = input("Masukkan username baru: ").lower()
        if username in akun:
            print("Username sudah digunakan. Silakan coba yang lain.")
        elif ' ' in username or not username:
            print("Username tidak boleh kosong atau mengandung spasi.")
        else:
            break
            
    password = input("Masukkan password baru: ")
    
    nama = input("Masukkan Nama Lengkap: ")
    alamat = input("Masukkan Alamat: ")
    no_hp = input("Masukkan Nomor HP: ")

    akun[username] = password
    profil[username] = {'nama': nama, 'alamat': alamat, 'no_hp': no_hp}
    koleksi_buku[username] = [] 

    print(f"\nRegistrasi untuk user '{username}' berhasil! Silakan login.")

def login():
    print("\n--- Halaman Login ---")
    username = input("Username: ").lower()
    password = input("Password: ")
    if username in akun and akun[username] == password:
        print(f"\nLogin berhasil! Selamat datang, {profil[username]['nama']}.")
        return username  
    else:
        print("\nUsername atau password salah. Coba lagi.")
        return None 

def lihat_buku(username):
    print(f"\n--- Koleksi Buku Milik {profil[username]['nama']} ---")
    koleksi = koleksi_buku[username]
    if not koleksi:
        print("Anda belum memiliki buku di koleksi.")
    else:
        for i, judul in enumerate(koleksi, 1):
            print(f"{i}. {judul}")
    return len(koleksi) > 0 

def tambah_buku(username):
    print("\n--- Tambah Buku Baru ---")
    judul_baru = input("Masukkan judul buku yang ingin ditambahkan: ")
    koleksi_buku[username].append(judul_baru)
    print(f"Buku '{judul_baru}' berhasil ditambahkan ke koleksi Anda.")

def ubah_buku(username):
    print("\n--- Ubah Judul Buku ---")
    ada_buku = lihat_buku(username)
    if not ada_buku:
        return 

    while True:
        try:
            pilihan = int(input("Pilih nomor buku yang ingin diubah: "))
            if 1 <= pilihan <= len(koleksi_buku[username]):
                judul_lama = koleksi_buku[username][pilihan - 1]
                judul_baru = input(f"Masukkan judul baru untuk '{judul_lama}': ")
                koleksi_buku[username][pilihan - 1] = judul_baru
                print(f"Judul buku berhasil diubah menjadi '{judul_baru}'.")
                break
            else:
                print("Nomor tidak valid.")
        except ValueError:
            print("Input harus berupa angka.")

def hapus_buku(username):
    print("\n--- Hapus Buku ---")
    ada_buku = lihat_buku(username)
    if not ada_buku:
        return

    while True:
        try:
            pilihan = int(input("Pilih nomor buku yang ingin dihapus: "))
            if 1 <= pilihan <= len(koleksi_buku[username]):
                buku_dihapus = koleksi_buku[username].pop(pilihan - 1)
                print(f"Buku '{buku_dihapus}' berhasil dihapus dari koleksi.")
                break
            else:
                print("Nomor tidak valid.")
        except ValueError:
            print("Input harus berupa angka.")
            
def lihat_profil(username):
    print(f"\n--- Profil Pengguna: {username} ---")
    data_profil = profil[username]
    print(f"Nama   : {data_profil['nama']}")
    print(f"Alamat : {data_profil['alamat']}")
    print(f"No. HP : {data_profil['no_hp']}")


def menu_pengguna(username):
    menu = ('Lihat Koleksi Buku', 'Tambah Buku', 'Ubah Judul Buku', 'Hapus Buku', 'Lihat Profil', 'Logout')
    
    while True:
        tampilkan_menu(menu)
        try:
            pilihan = int(input("Pilih menu: "))
            if pilihan == 1:
                lihat_buku(username)
            elif pilihan == 2:
                tambah_buku(username)
            elif pilihan == 3:
                ubah_buku(username)
            elif pilihan == 4:
                hapus_buku(username)
            elif pilihan == 5:
                lihat_profil(username)
            elif pilihan == 6:
                print("\nAnda telah logout. Sampai jumpa lagi!")
                break 
            else:
                print("Pilihan tidak valid.")
        except ValueError:
            print("Input harus berupa angka.")

def main():
    menu_awal = ('Login', 'Register', 'Keluar')
    while True:
        tampilkan_menu(menu_awal)
        try:
            pilihan = int(input("Pilih menu: "))
            if pilihan == 1:
                user_login = login()
                if user_login:
                    menu_pengguna(user_login)
            elif pilihan == 2:
                register()
            elif pilihan == 3:
                print("\nTerima kasih telah menggunakan Inkverse. Sampai jumpa!")
                break
            else:
                print("Pilihan tidak valid. Silakan coba lagi.")
        except ValueError:
            print("Input tidak valid. Harap masukkan angka.")

if __name__ == "__main__":
    main()