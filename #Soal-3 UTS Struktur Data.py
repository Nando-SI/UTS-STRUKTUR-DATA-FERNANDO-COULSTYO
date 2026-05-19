# 3. Buatlah proyek sederhana Sistem Playlist Musik menggunakan Circular Doubly Linked List.(Proyek Mini Sistem Manajement Playlist Musik)

# Deskripsi Proyek:
# Program digunakan untuk mengelola playlist lagu seperti aplikasi pemutar musik.

# Fitur Wajib:
    # 1. Tambah lagu
    # 2. Hapus lagu
    # 3. Tampilkan seluruh playlist
    # 4. Putar lagu berikutnya (next,
    # 5. Putar lagu sebelumnya (prev
    # 6. Putar playlist secara looping/circular
    # 7. Searching lagu berdasarkan judul

# Ketentuan Teknis:
# * Gunakan:
    # * class node
    # * Class CircularDoublyLinkedList
# * Setiap node menyimpan: 
    # * Judul lagu 
    # * Nama penyanyi 
# * Gunakan menu interaktif berbasis terminal.

class Node:
    def __init__(self, judul, penyanyi):
        self.judul = judul
        self.penyanyi = penyanyi
        self.next = None
        self.prev = None


class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None
        self.current = None

    def tambah_lagu(self, judul, penyanyi):
        lagu_baru = Node(judul, penyanyi)

        if self.head is None:
            self.head = lagu_baru
            lagu_baru.next = lagu_baru
            lagu_baru.prev = lagu_baru
            self.current = lagu_baru

        else:
            tail = self.head.prev

            tail.next = lagu_baru
            lagu_baru.prev = tail

            lagu_baru.next = self.head
            self.head.prev = lagu_baru

        print("Lagu berhasil ditambahkan!")

    def tampilkan_playlist(self):
        if self.head is None:
            print("Playlist kosong")
            return

        temp = self.head
        no = 1

        print("\n===== PLAYLIST =====")

        while True:
            print(f"{no}. {temp.judul} - {temp.penyanyi}")

            temp = temp.next
            no += 1

            if temp == self.head:
                break

    def now_playing(self):
        if self.current:
            print("\nNow Playing:")
            print(f"{self.current.judul} - {self.current.penyanyi}")

    def next_lagu(self):
        if self.current:
            self.current = self.current.next

            print("\nNext Lagu:")
            print(f"{self.current.judul} - {self.current.penyanyi}")

    def prev_lagu(self):
        if self.current:
            self.current = self.current.prev

            print("\nPrev Lagu:")
            print(f"{self.current.judul} - {self.current.penyanyi}")

    def cari_lagu(self, judul):
        if self.head is None:
            print("Playlist kosong")
            return

        temp = self.head

        while True:
            if temp.judul.lower() == judul.lower():
                print("Lagu ditemukan:")
                print(f"{temp.judul} - {temp.penyanyi}")
                return

            temp = temp.next

            if temp == self.head:
                break

        print("Lagu tidak ditemukan")

    def hapus_lagu(self, judul):
        if self.head is None:
            print("Playlist kosong")
            return

        temp = self.head

        while True:
            if temp.judul.lower() == judul.lower():

                if temp.next == temp:
                    self.head = None
                    self.current = None

                else:
                    temp.prev.next = temp.next
                    temp.next.prev = temp.prev

                    if temp == self.head:
                        self.head = temp.next

                    if temp == self.current:
                        self.current = temp.next

                print("Lagu berhasil dihapus!")
                return

            temp = temp.next

            if temp == self.head:
                break

        print("Lagu tidak ditemukan")

playlist = CircularDoublyLinkedList()

while True:
    print("\n===== MENU PLAYLIST =====")
    print("1. Tambah Lagu")
    print("2. Hapus Lagu")
    print("3. Tampilkan Playlist")
    print("4. Next Lagu")
    print("5. Prev Lagu")
    print("6. Cari Lagu")
    print("7. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        judul = input("Masukkan judul lagu: ")
        penyanyi = input("Masukkan nama penyanyi: ")
        playlist.tambah_lagu(judul, penyanyi)

    elif pilih == "2":
        judul = input("Masukkan judul lagu yang ingin dihapus: ")
        playlist.hapus_lagu(judul)

    elif pilih == "3":
        playlist.tampilkan_playlist()

    elif pilih == "4":
        playlist.next_lagu()

    elif pilih == "5":
        playlist.prev_lagu()

    elif pilih == "6":
        judul = input("Masukkan judul lagu yang dicari: ")
        playlist.cari_lagu(judul)

    elif pilih == "7":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")