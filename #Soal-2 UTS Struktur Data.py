# 2. Buatlah program Singly Linked List menggunakan Python.(Linked List)

# Ketenrtuan :

# 1. Program harus memiliki class:
    # * Node
    # * LinkedList

# 2. Implementasikan operasi berikut:
    # * Insert di awal
    # * Insert di akhir
    # * Traversal
    # * Searching data
    # * Delete node

# 3. Data yang digunakan berupa angka integer.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_awal(self, data):
        node_baru = Node(data)
        node_baru.next = self.head
        self.head = node_baru

    def insert_akhir(self, data):
        node_baru = Node(data)

        if self.head is None:
            self.head = node_baru
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = node_baru

    def tampilkan(self):
        temp = self.head

        while temp:
            print(temp.data, end=" -> ")

            temp = temp.next

        print("None")

    def cari(self, key):
        temp = self.head

        while temp:
            if temp.data == key:
                print("Data ditemukan")
                return

            temp = temp.next

        print("Data tidak ditemukan")

    def hapus(self, key):
        temp = self.head

        if temp and temp.data == key:
            self.head = temp.next
            print(f"Data {key} berhasil dihapus")
            return

        prev = None

        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            print("Data tidak ditemukan")
            return

        prev.next = temp.next

        print(f"Data {key} berhasil dihapus")


ll = LinkedList()

print("Insert: 10, 20, 30, 40")

ll.insert_akhir(10)
ll.insert_akhir(20)
ll.insert_akhir(30)
ll.insert_akhir(40)

print("\nHasil Linked List:")
ll.tampilkan()

print("\nCari data 30:")
ll.cari(30)

print("\nHapus data 20:")
ll.hapus(20)

ll.tampilkan()