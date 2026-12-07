import sys
import os

from KerjaDatabase import BG_YELLOW, bersihkan_layar; os.system("")

def punyaadmin(username, role, tanda2=False):
    import Gudang
    import Kasir
    import KerjaDatabase
    import Main

    while True:
                if tanda2:
                    print(f"{KerjaDatabase.BG_YELLOW}Anda saat ini sedang masuk dengan akun DEMO\nUsername: Admin. Password: Admin.{KerjaDatabase.RESET}")
                print("\n\033[33m---------Selamat Datang di Kontrol Admin---------\033[0m")
                print("Tugas apa yang ingin dilakukan?")
                print("1    : Manajemen User")
                print("2    : Buat laporan Penjualan")
                print("3    : Buka Menu Gudang")
                print("4    : Buka Menu Kasir")
                print("5    : Lihat laporan Laba")
                print("999  : Kembali ke Login")
                tugasadmin=input("0    : Untuk keluar\n\n").strip()
                match tugasadmin:
                    case "1":
                        while tugasadmin=="1":
                            print("\n1. Lihat User\n2. Tambah User\n3. Hapus User\n4. Aktifkan User\n5. Edit User\n0. Kembali\n")
                            pilih = input("Pilih aksi:\n").strip()
                            daftaruser=KerjaDatabase.spiluser("Pos")
                            if pilih == "1":
                                if len(daftaruser)<=0:
                                    print("\033[31mTidak terdapat User!\033[0m")
                                else:
                                    KerjaDatabase.tampilkan_user(daftaruser)
                                print("="*67+"\n")
                            elif pilih== "2":
                                KerjaDatabase.tambahuser()
                            elif pilih== "3":
                                if len(daftaruser)<=0:
                                    print("\033[31mTidak terdapat User!\033[0m")
                                else:
                                    KerjaDatabase.tampilkan_user(daftaruser)
                                KerjaDatabase.hapususer()
                            elif pilih=="4":
                                if len(daftaruser)<=0:
                                    print(f"{KerjaDatabase.RED}Tidak terdapat User!{KerjaDatabase.RESET}")
                                KerjaDatabase.diaktifkanuser()
                            elif pilih=="5":
                                if len(daftaruser)<=0:
                                    print("\033[31mTidak terdapat User!\033[0m")
                                else:
                                    KerjaDatabase.tampilkan_user(daftaruser)
                                    Nahidi=input("Masukkan ID User yang ingin Anda edit!\n")
                                    while not Nahidi.isalnum():
                                        Nahidi=input("Hanya masukkan huruf dan angka!")
                                    KerjaDatabase.edituser(Nahidi)
                            elif pilih=="0":
                                break
                            else:
                                print("\033[31mInput tidak valid!\033[0m")
                    case "2":
                            tahun = input("Masukkan tahun (contoh: 2026):\n").strip()
                            while not tahun.isdigit():
                                tahun=input("Masukkan angka yang valid!").strip()
                            tahun=int(tahun)
                            bulan = input("Masukkan bulan (1-12):\n").strip()
                            while not bulan.isdigit():
                                bulan=input("Masukkan angka yang valid!").strip()
                            bulan=int(bulan)
                            tanggal=input("Masukkan tanggal (1-31):\n").strip()
                            while not tanggal.isdigit():
                                tanggal=input("Masukkan angka yang valid!").strip()
                            tanggal=int(tanggal)

                            if 1 <= bulan <= 12:
                                hari_max = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                                if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
                                    hari_max[1] = 29

                                if 1 <= tanggal <= hari_max[bulan - 1]:
                                    tgl_cari = f"{tahun}-{bulan:02d}-{tanggal:02d}"
                                    KerjaDatabase.laporan(tgl_cari)
                                else:
                                    print("\033[31mTanggal tidak valid untuk bulan/tahun tersebut!\033[0m")
                            else:
                                print("\033[31mBulan tidak valid! Masukkan angka 1-12.\033[0m")
                    case "3":
                        KerjaDatabase.bersihkan_layar()
                        Gudang.Gudangnya(username,role)
                    case "4":
                        KerjaDatabase.bersihkan_layar()
                        Kasir.Kasirnya(role, username)
                    case "5":
                        while True:
                            tipe=input("\n1 : Simpel\n2 : Detail\n\n").strip()
                            if tipe=="1" or tipe=="2":
                                break
                            else:
                                print("\033[31mInput tidak Valid!\033[0m")
                        match tipe:
                            case "1":
                                tahun = input("Masukkan tahun (contoh: 2026):\n").strip()
                                while not tahun.isdigit():
                                    tahun=input("Masukkan angka yang valid!").strip()
                                tahun=int(tahun)
                                bulan = input("Masukkan bulan (1-12):\n").strip()
                                while not bulan.isdigit():
                                    bulan=input("Masukkan angka yang valid!").strip()
                                bulan=int(bulan)
                                tanggal=input("Masukkan tanggal (1-31):\n").strip()
                                while not tanggal.isdigit():
                                    tanggal=input("Masukkan angka yang valid!").strip()
                                tanggal=int(tanggal)
                                if 1 <= bulan <= 12:
                                    hari_max = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                                    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
                                        hari_max[1] = 29
                                    if 1 <= tanggal <= hari_max[bulan - 1]:
                                        tgl_cari = f"{tahun}-{bulan:02d}-{tanggal:02d}"
                                        KerjaDatabase.laba(tgl_cari, Kondisi="Lihat")
                                    else:
                                        print("\033[31mTanggal tidak valid untuk bulan/tahun tersebut!\033[0m")
                                else:
                                    print("\033[31mBulan tidak valid! Masukkan angka 1-12.\033[0m")
                            case "2":
                                tandaTA=False
                                tandabA=False
                                tandatA=False
                                tandaTK=False
                                tandabK=False
                                tandatK=False
                                tTA="0"
                                tbA="0"
                                ttA="0"
                                tTK="0"
                                tbK="0"
                                ttK="0"
                                while True:
                                    if tandaTA:
                                        tahunA = input(f"Masukkan tahun awal ({tTA}):\n").strip()
                                    else:
                                        tahunA = input("Masukkan tahun awal (contoh: 2025):\n").strip()
                                    while not tahunA.isdigit():
                                        tahunA=input("Masukkan angka yang valid!").strip()
                                    tTA=tahunA
                                    tahunA=int(tahunA)

                                    if tandabA:
                                        bulanA = input(f"Masukkan bulan awal ({tbA}):\n").strip()
                                    else:
                                        bulanA = input("Masukkan bulan awal (1-12):\n").strip()
                                    while not bulanA.isdigit():
                                        bulanA=input("Masukkan angka yang valid!").strip()
                                    tbA=bulanA
                                    bulanA=int(bulanA)
                                    tandabA=False
                                    if tandatA:
                                        tanggalA=input(f"Masukkan tanggal awal ({ttA}):\n").strip()
                                    else:
                                        tanggalA=input("Masukkan tanggal awal (1-31):\n").strip()
                                    while not tanggalA.isdigit():
                                        tanggalA=input("Masukkan angka yang valid!").strip()
                                    ttA=tanggalA
                                    tanggalA=int(tanggalA)
                                    tandatA=False

                                    if 1 <= bulanA <= 12:
                                        hari_max = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                                        if (tahunA % 4 == 0 and tahunA % 100 != 0) or (tahunA % 400 == 0):
                                            hari_max[1] = 29

                                        if 1 <= tanggalA <= hari_max[bulanA - 1]:
                                            tgl_cari = f"{tahunA}-{bulanA:02d}-{tanggalA:02d}"
                                            break
                                        else:
                                            print("\033[31mTanggal tidak valid untuk bulan/tahun tersebut!\033[0m")
                                            tandaTA=True
                                            tandabA=True
                                    else:
                                        print("\033[31mBulan tidak valid! Masukkan angka 1-12.\033[0m")
                                        tandaTA=True
                                while True:
                                    if tandaTK:
                                        tahun = input(f"Masukkan tahun akhir ({tTK}):\n")
                                    else:
                                        tahun = input("Masukkan tahun akhir (contoh: 2026):\n")
                                    while not tahun.isdigit():
                                        tahun=input("Masukkan angka yang valid!")
                                    tTK=tahun
                                    tahun=int(tahun)
                                    tandaTK=False
                                    if tandabK:
                                        bulan = input(f"Masukkan bulan akhir ({tbK}):\n")
                                    else:
                                        bulan = input("Masukkan bulan akhir (1-12):\n")
                                    while not bulan.isdigit():
                                        bulan=input("Masukkan angka yang valid!")
                                    tbK=bulan
                                    bulan=int(bulan)
                                    tandabK=False
                                    if tandatK:
                                        tanggal=input(f"Masukkan tanggal akhir ({ttK}):\n")
                                    else:
                                        tanggal=input("Masukkan tanggal akhir (1-31):\n")
                                    while not tanggal.isdigit():
                                        tanggal=input("Masukkan angka yang valid!")
                                    ttK=tanggal
                                    tanggal=int(tanggal)
                                    tandatK=False

                                    if 1 <= bulan <= 12:
                                        hari_max = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                                        if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
                                            hari_max[1] = 29

                                        if 1 <= tanggal <= hari_max[bulan - 1]:
                                            tgl_akhir = f"{tahun}-{bulan:02d}-{tanggal:02d}"
                                            KerjaDatabase.miriplaba(tgl_cari, tgl_akhir)
                                            break
                                        else:
                                            print("\033[31mTanggal tidak valid untuk bulan/tahun tersebut!\033[0m")
                                            tandaTK=True
                                            tandabK=True
                                    else:
                                        print("\033[31mBulan tidak valid! Masukkan angka 1-12.\033[0m")
                                        tandaTK=True

                    case "999":
                        KerjaDatabase.bersihkan_layar()
                        Main.Login()
                    case "0":
                        sys.exit()
                    case _:
                        print("\033[31mInput tidak valid!\033[0m")
