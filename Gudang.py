from ast import While
from copyreg import dispatch_table
from modulefinder import test
import sys
import os; os.system("")

import KerjaDatabase


def Gudangnya(username, role):
    import Main
    stok=KerjaDatabase.spilstok("ADMIN")
    from Admin import punyaadmin
    while True:
                print("\n\033[33m---------Selamat Datang di Bagian Gudang---------\033[0m")
                print("Tugas Apa yang Ingin Dijalankan?")
                print("1    : Data Barang")
                print("2    : Kelola Barang")
                print("999  : Kembali ke Login")
                print("0    : Keluar Menu")
                if role=="ADMIN":
                    print("000  : Kembali ke Menu Admin")
                tugas=input("\n")
                match tugas:
                    case "1":
                        while True:
                            print("\nPilih metode pengurutan:")
                            print("1. Ascending  (Gabungan A - Z)")
                            print("2. Descending (Gabungan Z - A)")
                            print("3. Berdasarkan Kategori")
                            print("4. Kembali")
                            metode = input("Masukkan pilihan:\n").strip()
                            if metode == "1" or metode == "2":
                                status_descending = True if metode == "2" else False
                                barang_terurut = KerjaDatabase.urutygy(role, descending=status_descending)
                                KerjaDatabase.tampilkan_barang({"": dict(barang_terurut)}, role, "=== DAFTAR SELURUH BARANG SMK MART ===")
                            elif metode == "3":
                                Sementara = KerjaDatabase.spilstok(role)
                                KerjaDatabase.tampilkan_barang(Sementara, role, "=== DAFTAR BARANG BERDASARKAN KATEGORI ===")
                            elif metode=="4":
                                break
                            else:
                                print("\033[31mMasukkan input yang valid!\033[0m")
                    case "2":
                        while True:
                            pilih2=input("1= Edit informasi barang (Edit nama barang/Harga Jual/Stok minimum)\n2= Restock barang\n3= Kurangi barang\n4= Tambahkan Barang Baru\n5= Pulihkan atau Hapus barang\n0= Kembali\n\n")
                            match pilih2:
                                case "1":
                                    cekstok=KerjaDatabase.spilstok(role)
                                    if cekstok=={}:
                                        print(f"{KerjaDatabase.RED}Data Barang kosong!{KerjaDatabase.RESET}")
                                        continue
                                    KerjaDatabase.tampilkan_barang(cekstok, role, "DAFTAR BARANG UNTUK DIUBAH", True)
                                    ubah=input("Masukkan ID barang yang ingin Anda edit!\n").upper().strip()
                                    while not ubah.isalnum():
                                        ubah=input("Hanya masukkan huruf dan angka!\n").upper().strip()
                                    try:
                                        namabaru=""
                                        slesai=False
                                        for _, isin in stok.items():
                                            for _, lain in isin.items():
                                                while slesai==False:
                                                    namabaru=input("Masukkan Nama Barangmu (Maksimal 22 karakter):\n").strip()
                                                    if  lain['Nama Barang']==namabaru:
                                                        print("\033[31mNama barang yang sama persis ditemukan, masukkan yang lain!:\033[0m")
                                                        continue
                                                    elif "|" in namabaru:
                                                        print("\033[31mTidak boleh terdapat '|' dalam nama barang\033[0m")
                                                        continue
                                                    elif len(namabaru)>22:
                                                        print("\033[31mNama Barang tidak boleh melebihi 22 karakter!\033[0m")
                                                        continue
                                                    else:
                                                        slesai=True
                                                        break
                                        hargabaru=input("Ubah harga jual menjadi berapa? (0 untuk lewati)\n")
                                        while not hargabaru.isdigit():
                                            hargabaru=input("Hanya masukkan angka yang valid!\n")
                                        hargabaru=int(hargabaru)
                                        minimbaru=input("Ubah stok minimum menjadi berapa? (0 untuk lewati)\n")
                                        while not minimbaru.isdigit():
                                            minimbaru=input("Hanya masukkan angka yang valid!\n")
                                        minimbaru=int(minimbaru)
                                        validasistok=KerjaDatabase.editbarang(ubah, namabaru,hargabaru,minimbaru)
                                        if validasistok=="Berubah":
                                            print("\033[32mPerubahan data berhasil!\033[0m")
                                            cekstok=KerjaDatabase.spilstok(role)
                                            for _, isikategori in cekstok.items():
                                                for Aidi, detail in isikategori.items():
                                                    if ubah==Aidi:
                                                        harga = f"Rp {detail['Harga']:,.0f}".replace(",", ".")
                                                        print(f"\n{'ID BARANG':<10} | {'NAMA BARANG':<30} | {'STOK':>10} | {'HARGA':>16}")
                                                        print("-"*75)
                                                        print(f"{Aidi:<10} | {detail['Nama Barang']:<30} | {detail['Stok']:>6} pcs | {harga:>16}")
                                                        if role=="ADMIN":
                                                            status = "Aktif" if detail['Kondisi']==1 else "Nonaktif"
                                                            print(f"Status: {status}")
                                        elif validasistok=="NoPerubahan":
                                            print("\033[33mTidak ada perubahan yang dilakukan!\033[0m")
                                        elif validasistok=="Belum":
                                            print("\033[31mID stok yang anda masukkan tidak valid!!\033[0m")
                                    except ValueError:
                                        print("\033[31mMasukkan angka yang valid!\033[0m")
                                case "2":
                                    cekstok=KerjaDatabase.spilstok(role)
                                    if cekstok=={}:
                                        print(f"{KerjaDatabase.RED}Data Barang kosong!{KerjaDatabase.RESET}")
                                        continue
                                    KerjaDatabase.tampilkan_barang(cekstok, role, "DAFTAR BARANG UNTUK RESTOK", True)
                                    ubah=input("Masukkan ID barang yang ingin Anda restock!\n").upper().strip()
                                    while not ubah.isalnum():
                                        ubah=input("Hanya masukkan huruf dan angka!\n").upper().strip()
                                    ditambah=input("Stoknya ingin ditambah berapa?\n")
                                    while not ditambah.isdigit():
                                        ditambah=input("Hanya masukkan angka bulat!\n")
                                    ditambah=int(ditambah)
                                    hasilrestok=KerjaDatabase.restokbarang(ubah, ditambah)
                                    match hasilrestok:
                                        case "Blum":
                                            print("\033[31mID tidak ditemukan!\033[0m")
                                        case "Udah":
                                            print("\033[32mBerhasil restock!\033[0m")
                                case "3":
                                    cekstok=KerjaDatabase.spilstok("ADMIN")
                                    if cekstok=={}:
                                        print(f"{KerjaDatabase.RED}Data Barang kosong!{KerjaDatabase.RESET}")
                                        continue
                                    tes=KerjaDatabase.tampilkan_barang(cekstok, role, "DAFTAR BARANG UNTUK DIKURANGI", True)
                                    if tes=="0":
                                        break
                                    else:
                                        ubah = tes
                                    while not ubah.isalnum():
                                        ubah=input("Hanya masukkan huruf dan angka!\n").upper().strip()
                                    while True:
                                        alasan=input("\nApa alasan anda mengurangi stok?\n1 : Salah ketik\n2 : Barang rusak/Kadaluwarsa\n\n").strip()
                                        match alasan:
                                            case "1":
                                                alasan="salket"
                                                break
                                            case "2":
                                                alasan="rsk"
                                                break
                                            case _:
                                                print("\033[31mMasukkan input yang valid!\033[0m")
                                    dikurang=input("Stoknya ingin dikurangi berapa?\n")
                                    while not dikurang.isdigit():
                                        dikurang=input("Hanya masukkan angka!\n")
                                    dikurang=int(dikurang)
                                    hapushasil=KerjaDatabase.kurangibarang(ubah, dikurang,alasan)
                                    match hapushasil:
                                        case "Blum":
                                            print("\033[31mID Barang tidak valid!\033[0m")
                                        case"Gk cukup":
                                            print("\033[31mStok tidak cukup!\033[0m")
                                        case "Dikurangi":
                                            print("\033[32mBarang berhasil dikurangi!\033[0m")
                                case "4":
                                    KerjaDatabase.nambahbarang()
                                case "5":
                                    cekstok=KerjaDatabase.spilstok(role)
                                    if cekstok=={}:
                                        print(f"{KerjaDatabase.RED}Data Barang kosong!{KerjaDatabase.RESET}")
                                        continue
                                    while True:
                                        try:
                                            opsi4=int(input("Ingin menghapus atau memulihkan barang?\n1= Hapus\n2= Pulihkan\n0= Keluar\n\n"))
                                        except ValueError:
                                            print("\033[31mMasukkan angka\033[0m")
                                            continue
                                        match opsi4:
                                            case 1:
                                                KerjaDatabase.hapusbarang()
                                            case 2:
                                                KerjaDatabase.diaktifkan()
                                            case 0:
                                                break
                                            case _:
                                                print("\033[31mMasukkan antara angka 1, 2, atau 0!\033[0m")
                                case "0":
                                    break
                    case "999":
                        KerjaDatabase.bersihkan_layar()
                        Main.Login()
                    case "0":
                        sys.exit()
                    case "000":
                        if role=="ADMIN":
                            KerjaDatabase.bersihkan_layar()
                            punyaadmin(username,role)
                        else:
                            print("\033[31mInput anda tidak valid!\033[0m")
                    case _:
                        print("\033[31mInput anda tidak valid!\033[0m")
