# 1. Buatlah program Python untuk mengelola data nilai mahasiswa menggunakan Python List.(Array dan Python List)

# Ketentuan:

# 1. Program harus menyimpan minimal 5 nilai mahasiswa ke dalam list 

# 2. Program harus dapat:
    # * Menampilkan seluruh nilai 
    # * Menambahkan nilai baru
    # * Menghapus salah satu nilai
    # * Menghitung rata-rata nilai
    # * Menampilkan nilai tertinggi dan terendah

# 3. Gunakan minimal:
    # * Perulangan (for atau while
    # * Percabangan (if)
    # * Function

# Program Array dan Python List

# Function menampilkan nilai
def tampilkan_nilai(data):
    print("Daftar Nilai:", data)

# Function menambah nilai
def tambah_nilai(data, nilai_baru):
    print("\nTambah nilai:", nilai_baru)
    data.append(nilai_baru)

    print("Data setelah ditambah:")
    print(data)

# Function menghapus nilai
def hapus_nilai(data, nilai_hapus):
    print("\nHapus nilai:", nilai_hapus)

    if nilai_hapus in data:
        data.remove(nilai_hapus)

        print("Data setelah dihapus:")
        print(data)
    else:
        print("Nilai tidak ditemukan")

# Function menghitung rata-rata
def hitung_rata_rata(data):
    rata = sum(data) / len(data)
    print("\nRata-rata nilai:", rata)

# Function nilai tertinggi dan terendah
def nilai_tertinggi_terendah(data):
    print("Nilai tertinggi:", max(data))
    print("Nilai terendah:", min(data))

nilai_mahasiswa = [70, 80, 90, 75, 85]

tampilkan_nilai(nilai_mahasiswa)

tambah_nilai(nilai_mahasiswa, 95)

hapus_nilai(nilai_mahasiswa, 75)

hitung_rata_rata(nilai_mahasiswa)

nilai_tertinggi_terendah(nilai_mahasiswa)