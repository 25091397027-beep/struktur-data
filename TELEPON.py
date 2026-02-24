# DEDUPLIKASI
def deduplikasi(data):
    sudah_ada = set()
    hasil = []
    
    for item in data:
        if item not in sudah_ada:
            hasil.append(item)
            sudah_ada.add(item)
    
    return hasil


# Contoh penggunaan
print(deduplikasi([1,2,2,3,4,1,5]))

#INTERSECTION DUA ARRAY
def intersection(list1, list2):
    hasil = []
    set2 = set(list2)
    
    for item in list1:
        if item in set2 and item not in hasil:
            hasil.append(item)
    
    return hasil


# Contoh penggunaan
print(intersection([1,2,3,4], [3,4,5,6]))

# ANAGRAM CHECK
def anagram(str1, str2):
    if len(str1) != len(str2):
        return False
    
    hitung1 = {}
    hitung2 = {}
    
    for huruf in str1:
        hitung1[huruf] = hitung1.get(huruf, 0) + 1
        
    for huruf in str2:
        hitung2[huruf] = hitung2.get(huruf, 0) + 1
    
    return hitung1 == hitung2


# Contoh penggunaan
print(anagram("listen", "silent"))

# FIRST RECURRING CHARACTER
def first_recurring(text):
    sudah_ada = set()
    
    for huruf in text:
        if huruf in sudah_ada:
            return huruf
        sudah_ada.add(huruf)
    
    return None


# Contoh penggunaan
print(first_recurring("abcaed"))

# BUKU TELEPON
def buku_telepon():
    kontak = {}
    
    while True:
        print("\nMenu:")
        print("1. Tambah Kontak")
        print("2. Cari Kontak")
        print("3. Tampilkan Semua")
        print("4. Keluar")
        
        pilihan = input("Pilih menu: ")
        
        if pilihan == "1":
            nama = input("Masukkan nama: ")
            nomor = input("Masukkan nomor: ")
            kontak[nama] = nomor
            print("Kontak berhasil ditambahkan.")
        
        elif pilihan == "2":
            nama = input("Masukkan nama yang dicari: ")
            if nama in kontak:
                print("Nomor:", kontak[nama])
            else:
                print("Kontak tidak ditemukan.")
        
        elif pilihan == "3":
            if kontak:
                for nama, nomor in kontak.items():
                    print(nama, ":", nomor)
            else:
                print("Belum ada kontak.")
        
        elif pilihan == "4":
            print("Program selesai.")
            break
        
        else:
            print("Pilihan tidak valid.")


# Untuk menjalankan program
# buku_telepon()