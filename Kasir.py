from ast import While
from pprint import PrettyPrinter
import sys
import os;os.system("")
from KerjaDatabase import simpanhari



def Kasirnya(role,username):
    from Admin import punyaadmin
    import Main
    import KerjaDatabase
    Viaipi=False
    lagi=""

    print("\n\033[33m---------Selamat Datang di Bagian Kasir---------\033[0m")

    selesai_belanja = False
    while not selesai_belanja:
        uang_pembeli=0
        keranjang = []
        total = 0
        temu=False
        print("\n\033[33mOpsi Kasir:\033[0m")
        print("1    : Cari/Lihat Barang")
        print("2    : Jual Barang (Masukkan ID)")
        print("999  : Kembali ke Login")
        print("0    : Keluar")
        if role=="ADMIN":
            print("000  : Kembali ke Menu Admin")
        opsi = input("\nPilih Opsi:\n")

        if opsi == "1":
            kluaropsi=opsi
            while kluaropsi=="1":
                kata_kunci = input("Masukkan nama/ID barang yang dicari atau barcode (0 untuk lihat semua)\n999. Keluar\n\n").lower().strip()
                f = KerjaDatabase.spilstok(role)
                if kata_kunci=="0":
                    KerjaDatabase.tampilkan_barang(f, role, "DAFTAR SELURUH BARANG SMK MART")
                elif kata_kunci.strip()=="999":
                    break
                else:
                    hasil_cari = {}
                    for kat, det in f.items():
                        for idi, laina in det.items():
                            if kata_kunci in idi.lower() or kata_kunci in laina['Nama Barang'].lower() or kata_kunci==laina['Barcode']:
                                hasil_cari.setdefault(kat, {})[idi] = laina
                    if hasil_cari:
                        KerjaDatabase.tampilkan_barang(hasil_cari, role, "HASIL PENCARIAN BARANG")
                    else:
                        print("\033[31mBarang tidak ditemukan!\033[0m")
        elif opsi == "2":
            Belilagi=True
            inilah=KerjaDatabase.spilstok("KASIR")
            id_dari_halaman = KerjaDatabase.tampilkan_barang(
                inilah, role, "DAFTAR BARANG UNTUK PENJUALAN", True,
                pilihan_langsung=True,
                keterangan="0 = Keluar ke menu kasir"
            )
            while Belilagi==True:
                if id_dari_halaman == "0":
                    break
                if id_dari_halaman:
                    idygy = id_dari_halaman.upper().strip()
                    id_dari_halaman = None
                else:
                    if Viaipi==True:
                        idygy=lagi
                    else:
                        idygy = input("Masukkan ID Barang yang dibeli oleh pelanggan!\n").upper().strip()
                while not idygy.isalnum():
                    idygy=input("Hanya masukkan huruf dan angka!\n").upper().strip()
                hasilbeli = KerjaDatabase.serch(idygy, role)
                if idygy.isdigit() and hasilbeli not in ("#$", "@#"):
                    beli=1
                    akhir,_,rincian=KerjaDatabase.transaksi(beli,hasilbeli)
                    if akhir == 0:
                        print("\033[31mPembelian gagal! Stok kurang atau ID tidak valid.\033[0m")
                    else:
                        keranjang=KerjaDatabase.keranjangnya(hasilbeli, keranjang, beli, akhir,rincian)
                        total += akhir
                        print(f"\033[32m\nBarang ditambahkan ke keranjang. Subtotal item ini: Rp {akhir:,.0f}\033[0m".replace(",", "."))
                        while True:
                            print(f"Total sementara: Rp {total:,.0f}".replace(",", "."))
                            if len(keranjang)>0:
                                print("\n\033[33m--- Isi Keranjang Sementara ---\033[0m")
                                for isi in keranjang:
                                    for idb, detail in isi.items():
                                        print(f"[{idb}] {detail['Nama Barang']} | Jumlah: {detail['Jumlah dibeli']} | Harga: Rp {detail['Harga']:,.0f}".replace(",", "."))
                                print(f"Total sementara: Rp {total:,.0f}".replace(",", "."))
                            elif len(keranjang)<=0:
                                print("\n\033[31mKeranjang saat ini sedang kosong!\033[0m")
                            lagi = input(
                                "Apakah pelanggan ingin membeli lagi?\n1= Ya\n2= Tidak\n3= Hapus Barang di keranjang\n"
                            )
                            if lagi=="2":
                                Belilagi=False
                                break
                            elif lagi== "1":
                                break
                            elif lagi== "3":
                                if len(keranjang)==0:
                                    print("\033[31mKeranjang saat ini sedang kosong!\033[0m")
                                else:
                                    idkeranjang=input("Masukkan ID barang di keranjang yang ingin dihapus!\n")
                                    for isi in keranjang:
                                        for idb, detail in isi.items():
                                            if idkeranjang==idb:
                                                temu=True
                                                jumlahdikurangi=input("Berapa jumlah yang ingin dikurangi?\n")
                                                while not jumlahdikurangi.isdigit():
                                                    jumlahdikurangi=input("Masukkan angka yang valid!")
                                                jumlahdikurangi=int(jumlahdikurangi)
                                                if 0< jumlahdikurangi<=detail['Jumlah dibeli']:
                                                    hasilkeranjang=KerjaDatabase.hapuskeranjang(jumlahdikurangi, idkeranjang, detail['Rincian'])
                                                    if hasilkeranjang==True:
                                                        total-=detail['Harga Satuan']*jumlahdikurangi
                                                        detail['Jumlah dibeli']-=jumlahdikurangi
                                                        detail['Harga']-=detail['Harga Satuan']*jumlahdikurangi
                                                        if detail['Jumlah dibeli']==0:
                                                            keranjang.remove(isi)
                                                        print("\033[32mBerhasil menghapus barang dari keranjang!\033[0m")
                                                    elif hasilkeranjang==False:
                                                        print("\033[31mGagal menghapus!\033[0m")
                                                elif jumlahdikurangi>detail['Jumlah dibeli']:
                                                    print("\033[31mJumlah yang dikurangi melebihi jumlah di keranjang!\033[0m")
                                            if temu:
                                                break
                                    if not temu:
                                        print("\033[31mTidak terdapat barang dengan ID terebut di keranjangmu!\033[0m")
                            elif lagi.isdigit():
                                amna=False
                                for _, kan in inilah.items():
                                    for _, ken in kan.items():
                                        if lagi==ken['Barcode']:
                                            amna=True
                                            break
                                    if amna==True:
                                        break
                                if amna==True:
                                    Viaipi=True
                                    break
                                else:
                                    print("\033[31mInput tidak valid!\033[0m")
                            else:
                                print("\033[31mInput tidak valid!\033[0m")
                elif hasilbeli == idygy:
                    while True:
                        try:
                            beli = int(input("Masukkan jumlah barang yang dibeli!\n"))
                        except ValueError:
                            print("\033[31mHarap masukkan angka!\033[0m")
                            continue
                        break

                    if beli > 0:
                        akhir,_,rincian=KerjaDatabase.transaksi(beli, hasilbeli)
                        if akhir == 0:
                            print("\033[31mPembelian gagal! Stok kurang atau ID tidak valid.\033[0m")
                        else:
                            keranjang=KerjaDatabase.keranjangnya(idygy, keranjang, beli, akhir,rincian)
                            total += akhir
                            print(f"\033[32m\nBarang ditambahkan ke keranjang. Subtotal item ini: Rp {akhir:,.0f}\033[0m".replace(",", "."))
                            while True:
                                print(f"Total sementara: Rp {total:,.0f}".replace(",", "."))
                                if len(keranjang)>0:
                                    print("\n\033[33m--- Isi Keranjang Sementara ---\033[0m")
                                    for isi in keranjang:
                                        for idb, detail in isi.items():
                                            print(f"[{idb}] {detail['Nama Barang']} | Jumlah: {detail['Jumlah dibeli']} | Harga: Rp {detail['Harga']:,.0f}".replace(",", "."))
                                    print(f"Total sementara: Rp {total:,.0f}".replace(",", "."))
                                elif len(keranjang)<=0:
                                    print("\n\033[31mKeranjang saat ini sedang kosong!\033[0m")
                                lagi = input(
                                    "Apakah pelanggan ingin membeli lagi?\n1= Ya\n2= Tidak\n3= Hapus Barang di keranjang\n"
                                )
                                match lagi:
                                    case "2":
                                        Belilagi=False
                                        break
                                    case "1":
                                        break
                                    case "3":
                                        if len(keranjang)==0:
                                            print("\033[31mKeranjang saat ini sedang kosong!\033[0m")
                                        else:
                                            idkeranjang=input("Masukkan ID barang di keranjang yang ingin dihapus!\n")
                                            for isi in keranjang:
                                                for idb, detail in isi.items():
                                                    if idkeranjang==idb:
                                                        temu=True
                                                        jumlahdikurangi=input("Berapa jumlah yang ingin dikurangi?\n")
                                                        while not jumlahdikurangi.isdigit():
                                                            jumlahdikurangi=input("\033[31mMasukkan angka yang valid!\033[0m")
                                                        jumlahdikurangi=int(jumlahdikurangi)
                                                        if 0< jumlahdikurangi<=detail['Jumlah dibeli']:
                                                            hasilkeranjang=KerjaDatabase.hapuskeranjang(jumlahdikurangi, idkeranjang, detail['Rincian'])
                                                            if hasilkeranjang==True:
                                                                total-=detail['Harga Satuan']*jumlahdikurangi
                                                                detail['Jumlah dibeli']-=jumlahdikurangi
                                                                detail['Harga']-=detail['Harga Satuan']*jumlahdikurangi
                                                                if detail['Jumlah dibeli']==0:
                                                                    keranjang.remove(isi)
                                                                print("\033[32mBerhasil menghapus barang dari keranjang!\033[0m")
                                                            elif hasilkeranjang==False:
                                                                print("\033[31mGagal menghapus!\033[0m")
                                                        elif jumlahdikurangi>detail['Jumlah dibeli']:
                                                            print("\033[31mJumlah yang dikurangi melebihi jumlah di keranjang!\033[0m")
                                                    if temu:
                                                        break
                                            if not temu:
                                                print("\033[31mTidak terdapat barang dengan ID terebut di keranjangmu!\033[0m")

                                    case _:
                                        print("\033[31mInput tidak valid!\033[0m")
                    else:
                        print("\033[31mJumlah barang harus lebih dari 0!\033[0m")
                elif hasilbeli=="@#":
                    print("\033[31mID Barang ini sedang nonaktif!\033[0m")
                elif hasilbeli=="#$":
                    print("\033[31mID barang yang anda masukkan tidak terdaftar!\033[0m")
                if Belilagi==False:
                    break

        elif opsi=="999":
            KerjaDatabase.bersihkan_layar()
            Main.Login()
        elif opsi=="0":
            sys.exit()
        elif opsi=="000" and role=="ADMIN":
            KerjaDatabase.bersihkan_layar()
            punyaadmin(username,role)
        else:
            print("\033[31mOpsi tidak valid!\033[0m")
        if len(keranjang) > 0:
            print("\n\033[33m================ PEMBAYARAN ================\033[0m")
            print(f"Total Belanja yang harus dibayar : Rp {total:,.0f}".replace(",", "."))
            while True:
                try:
                    uang_pembeli = int(input("Masukkan jumlah uang tunai pembeli : Rp "))
                    if uang_pembeli < total:
                        kurang = total - uang_pembeli
                        print(f"\033[31mMaaf, uang pembeli kurang Rp {kurang:,.0f}\033[0m".replace(",", "."))
                    elif uang_pembeli==total:
                        print("\033[32mUang pembeli pas!\033[0m")
                        kembalian=0
                        break
                    else:
                        kembalian = uang_pembeli - total
                        print(f"Kembalian yang harus diberikan   : Rp \033[33m{kembalian:,.0f}\033[0m".replace(",", "."))
                        break
                except ValueError:
                    print("\033[31mHarap masukkan angka nominal uang yang valid!\033[0m")

            KerjaDatabase.strok(username, keranjang, total, uang_pembeli, kembalian)
            modal = 0
            for isi in keranjang:
                for idb, detail in isi.items():
                    for rincian in detail['Rincian']:
                        modal += rincian['Ditambah'] * rincian['Harga Modal']
            kotorA=total-modal
            KerjaDatabase.simpanhari(kotor=kotorA)
            while True:
                pembeli=input("Apakah ada pembeli lagi?\nY= Kembali ke menu Kasir\nn= Kembali ke menu sebelumnya\n\n").upper().strip()
                match pembeli:
                    case "Y":
                        break
                    case "":
                        break
                    case "N":
                        selesai_belanja=True
                        break
                    case _:
                        print("\033[31mMasukkan input yang valid!\033[0m")
            if selesai_belanja==True:
                break
            else:
                pass
