from io import BufferedReader
import msvcrt
from pathlib import Path
from datetime import date, datetime
import random
import os
import ctypes
from shutil import register_unpack_format
from stat import FILE_ATTRIBUTE_COMPRESSED, FILE_ATTRIBUTE_HIDDEN; os.system("")
import hashlib
import hmac
import secrets

Basenya=Path(__file__).resolve().parent
Stok=Basenya/"Stok.txt"
User=Basenya/"User.txt"
Laporannya=Basenya/"Laporan.txt"
Kategori=Basenya/"Kategori.txt"
Ditelstok=Basenya/"Ditelstok.txt"
Labanya=Basenya/"Laba.txt"
Labahari=Basenya/"Labahari.txt"
Scrt=Basenya/".system"

RESET       = '\033[0m'   # Reset semua
BOLD        = '\033[1m'   # Tebal
DIM         = '\033[2m'   # Redup
ITALIC      = '\033[3m'   # Miring
UNDERLINE   = '\033[4m'   # Garis bawah
BLINK       = '\033[5m'   # Berkedip
REVERSE     = '\033[7m'   # Inversi (tukar fg/bg)
CONCEAL     = '\033[8m'   # Sembunyikan teks
STRIKE      = '\033[9m'   # Coret
# Standar
BLACK         = '\033[30m'
RED           = '\033[31m'
GREEN         = '\033[32m'
YELLOW        = '\033[33m'
BLUE          = '\033[34m'
MAGENTA       = '\033[35m'
CYAN          = '\033[36m'
WHITE         = '\033[37m'

# Bright
BRIGHT_BLACK   = '\033[90m'   # Gray
BRIGHT_RED     = '\033[91m'
BRIGHT_GREEN   = '\033[92m'
BRIGHT_YELLOW  = '\033[93m'
BRIGHT_BLUE    = '\033[94m'
BRIGHT_MAGENTA = '\033[95m'
BRIGHT_CYAN    = '\033[96m'
BRIGHT_WHITE   = '\033[97m'
# Standar
BG_BLACK         = '\033[40m'
BG_RED           = '\033[41m'
BG_GREEN         = '\033[42m'
BG_YELLOW        = '\033[43m'
BG_BLUE          = '\033[44m'
BG_MAGENTA       = '\033[45m'
BG_CYAN          = '\033[46m'
BG_WHITE         = '\033[47m'

# Bright
BG_BRIGHT_BLACK   = '\033[100m'
BG_BRIGHT_RED     = '\033[101m'
BG_BRIGHT_GREEN   = '\033[102m'
BG_BRIGHT_YELLOW  = '\033[103m'
BG_BRIGHT_BLUE    = '\033[104m'
BG_BRIGHT_MAGENTA = '\033[105m'
BG_BRIGHT_CYAN    = '\033[106m'
BG_BRIGHT_WHITE   = '\033[107m'
UKURAN_HALAMAN = 10

def frstrun():
    return not Scrt.exists()
def tulisflag():
    Scrt.write_text("1\n", encoding="utf-8")
def secrun():
    return not any(Basenya.glob("*.txt"))
def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")
    if os.name=="nt":
        FILE_ATTRIBUTE_HIDDEN =0x02
        ctypes.windll.kernel32.SetFileAttributesW(str(Scrt), FILE_ATTRIBUTE_HIDDEN)
def startup():
    Basenya.mkdir(parents=True, exist_ok=True)
    daftarfile={
        User:f"100001|Admin|ADMIN|{hashPewe('Admin')}|1\n",
        Stok:"",
        Ditelstok:"",
        Kategori:"",
        Labanya:"",
        Labahari:"",
        Laporannya:"",
    }
    for path, ni in daftarfile.items():
        if path.exists():
            continue
        path.write_text(ni, encoding='utf-8')
def tampilkan_halaman(data, cetak_baris, judul="DAFTAR DATA",
                      ukuran_halaman=UKURAN_HALAMAN,
                      keterangan="0 = Keluar",
                      pilihan_langsung=False,
                      bersihkan=True):
    data = list(data)
    if not data:
        if bersihkan:
            bersihkan_layar()
        print("\033[31mData tidak tersedia!\033[0m")
        return "0"
    halaman = 0
    total_halaman = (len(data) + ukuran_halaman - 1) // ukuran_halaman
    while True:
        if bersihkan:
            bersihkan_layar()
        bersihkan=True
        awal = halaman * ukuran_halaman
        akhir = awal + ukuran_halaman
        print("\033[33m" + judul + f" (Halaman {halaman + 1}/{total_halaman})\033[0m")
        cetak_baris(data[awal:akhir])
        if total_halaman == 1:
            print(keterangan)
        else:
            print(f"N = Halaman Selanjutnya | P = Halaman Sebelumnya | {keterangan}")
        pilihan = input().strip().upper()
        if pilihan == "N":
            if halaman < total_halaman - 1:
                halaman += 1
            else:
                print("\033[33mSudah berada di halaman terakhir.\033[0m")
        elif pilihan == "P":
            if halaman > 0:
                halaman -= 1
            else:
                print("\033[33mSudah berada di halaman pertama.\033[0m")
        elif pilihan == "0":
            if bersihkan:
                pass
            return "0"
        elif pilihan!="N" or pilihan!="P" or pilihan!="0" and pilihan.isalnum() or pilihan.isdigit():
            return pilihan
        else:
            print("\033[31mInput tidak valid. Gunakan N, P, 0, atau masukkan ID barang.\033[0m")
            bersihkan=False

def tampilkan_barang(data, role="BIASA", judul="DAFTAR BARANG",
                     pilihan_langsung=False, keterangan="0 = Keluar"):
    tanggal=datetime.now().date()
    items = []
    for kategori, isi in data.items():
        for aidi, detail in isi.items():
            items.append((kategori, aidi, detail))
    def cetak(baris):
        cadang=cadangan()
        print(f"{'ID BARANG':<10} | {'NAMA BARANG':<30} | {'STOK':>10} | {'HARGA':>16} | {'STOK MIN':>10} | {'STATUS':<10}")
        print("-" * 101)
        for _, aidi, detail in baris:
            harga = f"Rp {detail['Harga']:,.0f}".replace(",", ".")
            status = "Aktif" if detail['Kondisi'] == 1 else "Nonaktif"
            sbntr=detail['Stok Minimum']+3
            sbntr1=sbntr+detail['Stok Minimum']
            if sbntr==detail['Stok']:
                print(f"{aidi:<10} | {detail['Nama Barang']:<30} | {RED}{detail['Stok']:>6}{RESET} pcs | {harga:>16} | {detail['Stok Minimum']:>10} | {status if role == 'ADMIN' else '':<10}")
            elif sbntr<detail['Stok']<sbntr1:
                print(f"{aidi:<10} | {detail['Nama Barang']:<30} | {YELLOW}{detail['Stok']:>6}{RESET} pcs | {harga:>16} | {detail['Stok Minimum']:>10} | {status if role == 'ADMIN' else '':<10}")
            elif sbntr1<detail['Stok']:
                print(f"{aidi:<10} | {detail['Nama Barang']:<30} | {GREEN}{detail['Stok']:>6}{RESET} pcs | {harga:>16} | {detail['Stok Minimum']:>10} | {status if role == 'ADMIN' else '':<10}")
            for ni in cadang:
                if ni['ID']==aidi and ni['Kedaluwarsa']!="-" and ni['Ditambah']>0:
                    kedal=datetime.strptime(ni['Kedaluwarsa'], "%Y-%m-%d").date()
                    tinggal=(kedal-tanggal).days
                    if tinggal>0 and tinggal<=30:
                        print(f"    {BOLD}{RED}{ni['Ditambah']}{RESET} {BOLD}dari stok akan kedaluwarsa dalam {RED}{tinggal}{RESET} {BOLD}hari lagi, {RED}SEGERA KELUARKAN DARI STOK!{RESET}")
                    elif tinggal<=0:
                        print(f"    {RED}{ni['Ditambah']}{RESET} dari stok sudah kedaluwarsa, {RED}{BOLD}SEGERA KELUARKAN DARI STOK!{RESET}")
        print("=" * 101)
        print(f"{GREEN}HIJAU{RESET}: Masih banyak.  {YELLOW}KUNING{RESET}: Aman.  {RED}MERAH{RESET}: Mendekati Stok Minimum.")
        print("=" * 101)
    return tampilkan_halaman(items, cetak, judul,
                             pilihan_langsung=pilihan_langsung,
                             keterangan=keterangan)

def tampilkan_user(data, judul="DAFTAR USER SMK MART"):
    def cetak(baris):
        print(f"{'ID USER':<10} | {'USERNAME':<18} | {'ROLE':<20} | {'KONDISI':<10}")
        print("-" * 67)
        for aidi, user in baris:
            kondisi = "Aktif" if user.get("Kondisi", "1") == "1" else "Nonaktif"
            print(f"{aidi:<10} | {user['Username']:<18} | {user['Role']:<20} | {kondisi:<10}")
        print("=" * 67)
    return tampilkan_halaman(list(data.items()), cetak, judul, bersihkan=False)


def hashPewe(password):
    salt = secrets.token_bytes(16)
    hasil = hashlib.pbkdf2_hmac(
        'sha256', password.encode('utf-8'), salt, 600000
    )
    return f"pbkdf2_sha256${salt.hex()}${hasil.hex()}"

def cekPewe(password, tersimpan):
    if tersimpan.startswith("pbkdf2_sha256$"):
        try:
            algoritma, salt, hashRil = tersimpan.split('$', 2)
            if algoritma != "pbkdf2_sha256":
                return False, False
            hasil = hashlib.pbkdf2_hmac(
                'sha256', password.encode('utf-8'), bytes.fromhex(salt), 600000
            ).hex()
            return hmac.compare_digest(hasil, hashRil), False
        except (ValueError, TypeError):
            return False, False

    return hmac.compare_digest(password, tersimpan), True

def spilstok(job):
    stok = {}
    try:
        with Stok.open('r',encoding='utf-8') as file:
            for line in file:
                if line.strip():
                    parts = line.strip().split('|')
                    kat = parts[0]
                    aidi = parts[1]
                    nama = parts[2]
                    stok_jml = int(parts[3])
                    harga = int(parts[4])
                    stok_min = int(parts[5])
                    aktif = int(parts[6]) if len(parts) > 6 else 1
                    barcode=parts[7] if len(parts)>7 else "-"
                    if barcode=="":
                        barcode="-"

                    if job == "EXC" and aktif==1 or job!="ADMIN" and job!="EXC" and aktif==0:
                        continue
                    if kat not in stok:
                        stok[kat] = {}
                    stok[kat][aidi] = {
                        'Nama Barang': nama,
                        'Stok': stok_jml,
                        'Harga': harga,
                        'Stok Minimum': stok_min,
                        'Kondisi': aktif,
                        'Barcode':barcode
                    }
    except FileNotFoundError:
        pass
    return stok
def cadangan():
    cadangan=[]
    try:
        with Ditelstok.open('r', encoding='utf-8') as file:
            for line in file:
                parts=line.strip().split('|')
                idi=parts[0]
                urut=int(parts[1])
                tanggal=parts[2]
                stoktambah=int(parts[3])
                modal=int(parts[4])
                kedal=parts[5] if len(parts)>5 else "-"
                if kedal=="":
                    kedal="-"

                cadangan.append({
                    'ID':idi,
                    'Urut':urut,
                    'Tanggal':tanggal,
                    'Ditambah':stoktambah,
                    'Harga Modal':modal,
                    'Kedaluwarsa':kedal
                })
    except FileNotFoundError:
        pass
    return cadangan
def spiluser(Tanda):
    users = {}
    try:
        with User.open('r',encoding='utf-8') as file:
            for line in file:
                if line.strip():
                    parts = line.strip().split('|')
                    aidi = parts[0]
                    uname = parts[1]
                    role = parts[2]
                    pwd = parts[3]
                    kondisi = parts[4]
                    if Tanda=="Neg":
                        if kondisi=="0":
                            users[aidi] = {
                                "Username": uname,
                                "Role": role,
                                "Password": pwd,
                                "Kondisi": kondisi
                            }
                        else:
                            pass
                    elif Tanda=="Pos":
                        if kondisi=="1":
                            users[aidi] = {
                                "Username": uname,
                                "Role": role,
                                "Password": pwd,
                                "Kondisi": kondisi
                            }
                        else:
                            pass
                    elif Tanda=="Uni":
                        users[aidi] = {
                            "Username": uname,
                            "Role": role,
                            "Password": pwd,
                            "Kondisi": kondisi
                        }

    except FileNotFoundError:
        pass
    return users

def tambahuser():
    users = spiluser("Uni")
    gkaman=True
    lewatR=False
    lewatP=False
    lewatU=False
    roleC=""
    pwdC=""
    unameC=""
    pwd=""
    while True:
        print("\n== Tambah User Baru ==")
        if lewatU:
            uname = input(f"\n0 untuk keluar\nMasukkan Username (Enter jika maksud anda: {unameC}):\n").strip()
            if uname =="":
                uname=unameC
        else:
            uname = input("\n0 untuk keluar\nMasukkan Username (Tidak boleh mengandung spasi dan '|'):\n").strip()
        if uname=="0".strip():
            return
        while " " in uname or "\t" in uname or "|" in uname:
            if " " in uname or "\t" in uname:
                uname=input("Username tidak boleh berisi spasi!\n")
            if "|" in uname:
                uname=input("Username tidak boleh berisi '|'\n")
        unameC=uname
        lewatU=False
        if lewatR:
            role = input(f"Masukkan Role (Enter jika maksud anda: {roleC}):\n").upper().strip()
            if role=="":
                role=roleC
        else:
            role = input("Masukkan Role (Admin/Kasir/Pengelola Gudang):\n").upper().strip()
        roleC=role
        lewatR=False
        if role=="ADMIN" or role=="KASIR" or role=="PENGELOLA GUDANG":
            if lewatP:
                pwd = input(f"Masukkan Password (Enter jika maksud anda: {pwdC}):\n").strip()
                if pwd=="":
                    pwd=pwdC
            else:
                pwd = input("Masukkan Password (Tidak boleh mengandung spasi dan '|'):\n").strip()
            while " " in pwd or "\t" in pwd or "|" in pwd:
                if " " in pwd or "\t" in pwd:
                    pwd=input("Password tidak boleh berisi spasi!\n")
                if "|" in pwd:
                    pwd=input("Password tidak boleh berisi '|'\n")
            pwdC=pwd
            lewatP=False
            if uname=="" or role=="" or pwd=="":
                print("Semua kolom harus diisi")
            elif "|" in uname or "|" in pwd or "|" in role:
                print("Nama, Role, atau Password tidak boleh mengandung '|'!")
            else:
                for _,isi in users.items():
                        if isi['Username']==uname:
                            print("Username telah digunakan, gunakan yang lain!")
                            lewatP=True
                            lewatR=True
                            break
                        else:
                            gkaman=False
        else:
            print("Pilih salah satu di antara Admin, Kasir, atau Pengelola Gudang!")
            lewatP=True
            lewatU=True
        if gkaman==False:
            break
    yangada=True
    while True:
        aidi=str(random.randrange(100000,999999))
        yangada=False
        for iduser in users.keys():
            if iduser.strip()==aidi:
                yangada=True
                break
        if yangada==False:
            break
    users[aidi] = {"Username": uname, "Role": role, "Password": hashPewe(pwd)}

    with User.open('w',encoding='utf-8') as file:
        for id_u, det in users.items():
            file.writelines(f"{id_u}|{det['Username']}|{det['Role']}|{det['Password']}|{det.get('Kondisi', '1')}\n")
    print("User berhasil ditambahkan!")

def spillaporan():
    laporan = {}
    try:
        with Laporannya.open('r',encoding='utf-8') as file:
            for line in file:
                if line.strip():
                    parts = line.strip().split('|')
                    tanggal = parts[1]
                    kasir = parts[2]
                    terjual = int(parts[3])
                    pembelian = int(parts[4])
                    uang=int(parts[5])
                    kembalian=int(parts[6])
                    barang_raw = parts[7]

                    tgl_kunci = tanggal.split(' ')[0]

                    if tgl_kunci not in laporan:
                        laporan[tgl_kunci] = []

                    list_barang = []
                    if barang_raw:
                        items = barang_raw.split('#')
                        for item in items:
                            b_parts = item.split(';')
                            idb = b_parts[0]
                            nama = b_parts[1]
                            jml = int(b_parts[2])
                            hrg_sat = int(b_parts[3])
                            hrg_tot = int(b_parts[4])
                            list_barang.append({
                                idb: {
                                    "Nama Barang": nama,
                                    "Jumlah dibeli": jml,
                                    "Harga Satuan": hrg_sat,
                                    "Harga": hrg_tot,
                                    "Modal": int(b_parts[5]) if len(b_parts) > 5 else 0
                                }
                            })

                    laporan[tgl_kunci].append({
                        "Tanggal": tanggal,
                        "Kasir": kasir,
                        "Total Terjual": terjual,
                        "Total Pembelian": pembelian,
                        "Uang Pembeli": uang,
                        "Kembalian": kembalian,
                        "Barang yang dibeli": list_barang
                    })
    except FileNotFoundError:
        pass
    return laporan

def simpanstok(dataterbaru):
    with Stok.open('w',encoding='utf-8') as file:
        for kat, isikat in dataterbaru.items():
            for aidi, detail in isikat.items():
                kondisi = detail.get('Kondisi', 1)
                file.write(f"{kat}|{aidi}|{detail['Nama Barang']}|{detail['Stok']}|{detail['Harga']}|{detail['Stok Minimum']}|{kondisi}|{detail['Barcode']}\n")
def simpancadang(Ini):
    with Ditelstok.open('w', encoding='utf-8') as file:
        for isi in Ini:
            file.write(f"{isi['ID']}|{isi['Urut']}|{isi['Tanggal']}|{isi['Ditambah']}|{isi['Harga Modal']}|{isi['Kedaluwarsa']}\n")
def simpanlaporan(omtewe, bulan):
    with Laporannya.open('a',encoding='utf-8') as file:
        barang_strings = []
        for item in omtewe['Barang yang dibeli']:
            for idb, detail in item.items():
                modal = sum(isi['Ditambah'] * isi['Harga Modal'] for isi in detail.get('Rincian', []))
                b_str = f"{idb};{detail['Nama Barang']};{detail['Jumlah dibeli']};{detail['Harga Satuan']};{detail['Harga']};{modal}"
                barang_strings.append(b_str)
        barang_gabungan = "#".join(barang_strings)

        baris = f"{bulan}|{omtewe['Tanggal']}|{omtewe['Kasir']}|{omtewe['Total Terjual']}|{omtewe['Total Pembelian']}|{omtewe['Uang Pembeli']}|{omtewe['Kembalian']}|{barang_gabungan}\n"
        file.write(baris)

def BucketSort(IsiKategori1, descending=False):
    daftar_barang = list(IsiKategori1.items())
    buckets = [[] for _ in range(26)]

    for Aidi, detail in daftar_barang:
        huruf_awal = Aidi[0].upper()
        index_keranjang = ord(huruf_awal) - 65
        if index_keranjang < 0 or index_keranjang > 25:
            index_keranjang = 0
        buckets[index_keranjang].append((Aidi, detail))

    if descending == True:
        buckets.reverse()

    hasil_akhir = []
    for keranjang in buckets:
        keranjang.sort(key=lambda x: x[0], reverse=descending)
        hasil_akhir.extend(keranjang)

    return hasil_akhir

def urutygy(job, descending=False):
    Sementara = spilstok(job)
    semua_barang = {}

    for _, IsiKategori in Sementara.items():
        semua_barang.update(IsiKategori)

    return BucketSort(semua_barang, descending=descending)

def login(usernamecek, passwordcek):
    loginkan = spiluser("Uni")
    kondisilogin = ""

    for aidi, detailuser in loginkan.items():
        cocok, password_lama = cekPewe(
            passwordcek, detailuser['Password']
        )

        if detailuser['Username'] == usernamecek and cocok:
            if detailuser['Kondisi'] == "0":
                print("\033[31mAkun ini sedang dinonaktifkan!\033[0m")
                break

            if password_lama:
                detailuser['Password'] = hashPewe(passwordcek)
                loginkan[aidi]['Password'] = detailuser['Password']

                with User.open('w', encoding='utf-8') as file:
                    for id_u, det in loginkan.items():
                        file.write(
                            f"{id_u}|{det['Username']}|{det['Role']}|"
                            f"{det['Password']}|{det['Kondisi']}\n"
                        )

            if detailuser['Role'].upper() == "ADMIN":
                kondisilogin = "YaAdmin"
            elif detailuser['Role'].upper() == "KASIR":
                kondisilogin = "YaKasir"
            elif detailuser['Role'].upper() == "PENGELOLA GUDANG":
                kondisilogin = "YaGudang"
            break

    return kondisilogin

def editbarang(Aidibarang, namabaru, hargabaru, minimalbaru):
    cekdata=spilstok("ADMIN")
    berhasiledit="Belum"
    for _, detailygy in cekdata.items():
        for AidiT, ditel in detailygy.items():
            if AidiT==Aidibarang:
                if namabaru=="0":
                    berhasiledit="NoPerubahan"
                else:
                    ditel['Nama Barang']=namabaru
                    berhasiledit="Berubah"
                if hargabaru==0:
                    if berhasiledit!="Berubah":
                        berhasiledit="NoPerubahan"
                else:
                    ditel['Harga']=hargabaru
                    berhasiledit="Berubah"
                if minimalbaru==0:
                    if berhasiledit!="Berubah":
                        berhasiledit="NoPerubahan"
                else:
                    ditel['Stok Minimum']=minimalbaru
                    berhasiledit="Berubah"
                simpanstok(cekdata)
                break
        if berhasiledit!="Belum":
            break
    return berhasiledit

def restokbarang(Aidinya, nambah):
    datanya=spilstok("ADMIN")
    cadang=cadangan()
    hasil="Blum"
    total=0
    kdl="-"
    urut=0
    w=datetime.now()
    Posisi=w.strftime("%Y-%m-%d")
    for _, detailygy in datanya.items():
        for Idikan, ditel in detailygy.items():
            if Idikan==Aidinya:
                for isi in cadang:
                    if Aidinya==isi['ID'] and urut<isi['Urut']:
                        urut=isi['Urut']
                        kdl=isi['Kedaluwarsa']
                urut+=1
                modal=input("Masukkan modal dari barang ini (Per barang)\n")
                while not modal.isdigit():
                    modal=input("Hanya masukkan angka!")
                modal=int(modal)
                ditel['Stok']+=nambah
                if kdl!="-":
                    kdl=input("Masukkan tanggal kedarluwarsa barang\n").strip()
                    hasil=tanggalcoy(kdl)
                    while hasil is not True:
                        if hasil=="!valid":
                            kdl=input("Masukkan tanggal kedarluwarsa yang valid!\n").strip()
                        elif hasil=="lewat":
                            kdl=input("Tanggal yang Anda masukkan sudah lewat!\n").strip()
                        if hasil is not True:
                            hasil=tanggalcoy(kdl)
                simpanstok(datanya)
                cadang.append({
                    'ID':Aidinya,
                    'Urut':urut,
                    'Tanggal':Posisi,
                    'Ditambah':nambah,
                    'Harga Modal':modal,
                    'Kedaluwarsa':kdl
                })
                total=nambah*modal
                simpanhari(modal=total)
                simpancadang(cadang)
                hasil="Udah"
                break
        if hasil=="Udah":
            break
    return hasil

def hapusbarang():
    print("\n\033[33m== Nonaktifkan Barang ==\033[0m")
    cekdata = spilstok("BIASA")
    tampilkan_barang(cekdata, "BIASA", "DAFTAR BARANG UNTUK DINONAKTIFKAN")
    semua = spilstok("ADMIN")
    Aidibarang = input("Masukkan ID barang yang ingin dinonaktifkan:\n").upper()
    ditemukan = False
    for _, isikategori in cekdata.items():
        for idi1, _ in isikategori.items():
            if Aidibarang == idi1:
                for _, isina in semua.items():
                    for idi2, inilo in isina.items():
                        if idi2 == Aidibarang:
                            inilo['Kondisi'] = 0
                            print(f"\033[32mBarang {Aidibarang} berhasil dinonaktifkan!\033[0m")
                            ditemukan = True
                            break
                    if ditemukan:
                        break
                break
        if ditemukan:
            break
    if not ditemukan:
        print("\033[31mID barang tidak ditemukan!\033[0m")
    else:
        simpanstok(semua)
def serch(Aidibarang, role):
    cadang=cadangan()
    otw=spilstok(role)
    tanggal=datetime.now().date()
    for _, isinya in otw.items():
        for Aidiya, ditails in isinya.items():
            if Aidibarang==Aidiya or Aidibarang==ditails['Barcode']:
                if role=="ADMIN":
                    if ditails['Kondisi']==0:
                        return "@#"
                    elif ditails['Kondisi']==1:
                        print("\n\033[33m>> Ditemukan!\033[0m")
                        print(f"{'ID BARANG':<10} | {'NAMA BARANG':<30} | {'STOK':>10} | {'HARGA':>16}")
                        print("-"*75)
                        harga = f"Rp {ditails['Harga']:,.0f}".replace(",", ".")
                        print(f"{Aidiya:<10} | {ditails['Nama Barang']:<30} | {ditails['Stok']:>6} pcs | {harga:>16}")
                        for ini in cadang:
                            if ini['ID']==Aidiya and ini['Kedaluwarsa']!="-" and ini['Ditambah']>0:
                                kedal=datetime.strptime(ini['Kedaluwarsa'], "%Y-%m-%d").date()
                                tinggal=(kedal-tanggal).days
                                if tinggal>0 and tinggal<=30:
                                    print(f"    {BOLD}{RED}{ini['Ditambah']}{RESET} {BOLD}dari stok akan kedaluwarsa dalam {RED}{tinggal}{RESET} {BOLD}hari lagi, {RED}SEGERA KELUARKAN DARI STOK!{RESET}")
                                elif tinggal<=0:
                                    print(f"    {RED}{ini['Ditambah']}{RESET} dari stok sudah kedaluwarsa, {RED}{BOLD}SEGERA KELUARKAN DARI STOK!{RESET}")
                        return Aidiya
                else:
                    if ditails['Kondisi']==0:
                        pass
                    elif ditails['Kondisi']==1:
                        print("\n\033[33m>> Ditemukan!\033[0m")
                        print(f"{'ID BARANG':<10} | {'NAMA BARANG':<30} | {'STOK':>10} | {'HARGA':>16}")
                        print("-"*75)
                        harga = f"Rp {ditails['Harga']:,.0f}".replace(",", ".")
                        print(f"{Aidiya:<10} | {ditails['Nama Barang']:<30} | {ditails['Stok']:>6} pcs | {harga:>16}")
                        for ini in cadang:
                            if ini['ID']==Aidiya and ini['Kedaluwarsa']!="-" and ini['Ditambah']>0:
                                kedal=datetime.strptime(ini['Kedaluwarsa'], "%Y-%m-%d").date()
                                tinggal=(kedal-tanggal).days
                                if tinggal>0 and tinggal<=30:
                                    print(f"    {BOLD}{RED}{ini['Ditambah']}{RESET} {BOLD}dari stok akan kedaluwarsa dalam {RED}{tinggal}{RESET} {BOLD}hari lagi, {RED}SEGERA KELUARKAN DARI STOK!{RESET}")
                                elif tinggal<=0:
                                    print(f"    {RED}{ini['Ditambah']}{RESET} dari stok sudah kedaluwarsa, {RED}{BOLD}SEGERA KELUARKAN DARI STOK!{RESET}")

                        return Aidiya

    return "#$"

def transaksi(jumlahbeli, aidibrg):
    ambil=spilstok("ADMIN")
    waktu=datetime.now()
    cadang=cadangan()
    dikurang=0
    ringkas=0
    for _, lain1 in ambil.items():
        for aidi, lain2 in lain1.items():
            if aidi==aidibrg or aidibrg==lain2['Barcode']:
                aidibrg=aidi
                if lain2['Kondisi']==0:
                    return ringkas, 0,[]
                for iskan in cadang:
                    if iskan['ID']==aidibrg and iskan['Kedaluwarsa']!="-":
                        isiwaktu=datetime.strptime(iskan['Kedaluwarsa'], "%Y-%m-%d")
                        if isiwaktu.date()<=waktu.date():
                            dikurang+=iskan['Ditambah']
                kanya=lain2['Stok']-dikurang
                if kanya>=jumlahbeli:
                    if aidibrg==lain2['Barcode']:
                        aidibrg=aidi
                    modal, rincian=hitungbersih(aidibrg, jumlahbeli)
                    lain2['Stok']-=jumlahbeli
                    simpanstok(ambil)
                    ringkas=hitungharga(jumlahbeli, lain2['Harga'])
                    return ringkas, modal, rincian
                else:
                    print("\033[31mStok barang tidak cukup!\033[0m")
                    return ringkas, 0, []
    return ringkas, 0, []

def hitungharga(jumlah, hargabrg):
    ringkas=hargabrg*jumlah
    return ringkas

def keranjangnya(idygy, keranjang, beli, akhir,rincian):
    z=spilstok("ADMIN")
    ditemukan = False
    for _, ntar in z.items():
        for idi, sisay in ntar.items():
            if idi == idygy or idygy==sisay['Barcode']:
                ditemukan = True
                dikeranjang=False
                for item in keranjang:
                    if idygy in item:
                        item[idygy]['Jumlah dibeli']+=beli
                        item[idygy]['Harga']+=akhir
                        item[idygy]['Rincian'].extend(isina.copy() for isina in rincian)
                        dikeranjang=True
                        break
                if not dikeranjang:
                    keranjang.append({
                        idygy:{
                            'Nama Barang': sisay['Nama Barang'],
                            'Jumlah dibeli': beli,
                            'Harga Satuan': sisay['Harga'],
                            'Harga': akhir,
                            'Rincian':[isi.copy() for isi in rincian]
                        }
                    })
                break
        if ditemukan==True:
            break
    return keranjang

def strok(username, keranjang, total, uang, kembalian):
    w=datetime.now()
    Posisi=w.strftime("%Y-%m-%d %H:%M")
    khusus=w.strftime("%Y-%m-%d")
    bulan=w.strftime("%m")
    terjual=0
    print("\n\033[33m================= STRUK PEMBELIAN =================\033[0m")
    print(f"Kasir : {username}")
    no = 1
    for isi in keranjang:
        for idb, detail in isi.items():
                print(f"{no}. {detail['Nama Barang']} (ID: {idb})")
                print(f"    Jumlah        : {detail['Jumlah dibeli']}")
                print(f"    Harga Satuan  : Rp {detail['Harga Satuan']:,.0f}".replace(",", "."))
                print(f"    Subtotal      : Rp {detail['Harga']:,.0f}".replace(",", "."))
                no += 1
                terjual += detail['Jumlah dibeli']
    print("-----------------------------------------------------")
    print(f"TOTAL BELANJA   : Rp {total:,.0f}".replace(",", "."))
    print(f"TUNAI DIBAYAR   : Rp {uang:,.0f}".replace(",", "."))
    print(f"KEMBALIAN       : Rp {kembalian:,.0f}".replace(",", "."))
    print()
    print(f"Waktu Pembelian : {Posisi}")
    print("=====================================================\n")

    formatakhir={
        "Tanggal": Posisi,
        "Kasir": username,
        "Total Terjual": terjual,
        "Total Pembelian": total,
        "Uang Pembeli": uang,
        "Kembalian": kembalian,
        "Barang yang dibeli": keranjang,
    }
    simpanlaporan(formatakhir, bulan)
    laba(khusus, Kondisi="Tulis")

def nambahbarang():
    print("\033[33m================================================\033[0m")
    print("\033[33m             Penambahan Barang Baru\033[0m")
    print("\033[33m================================================\033[0m\n")
    cadang=cadangan()

    w=datetime.now()
    Posisi=w.strftime("%Y-%m-%d")
    Sukiaman = {}
    try:
        with Kategori.open("r",encoding='utf-8') as file_kat:
            for line in file_kat:
                if line.strip():
                    p = line.strip().split('|')
                    Sukiaman[p[0]] = p[1]
    except FileNotFoundError:
        print("\033[31mFile Kategori.txt tidak ditemukan!\033[0m")
        return

    print("\033[33mKategori tersedia:\033[0m")
    for k in Sukiaman:
        print(f"- {k.title()}")

    print("\033[33m- [Atau ketik 'BARU' untuk membuat kategori baru]\033[0m")

    kat = input("\nMasukkan kategori barangmu (0 untuk kembali):\n").lower().strip()

    if kat == "baru":
        kat = input("Masukkan nama kategori baru (contoh: minuman):\n").lower()
        if kat in Sukiaman:
            print("\033[33mKategori tersebut ternyata sudah terdaftar!\033[0m")
            inisial = Sukiaman[kat]
        else:
            while True:
                inisial = input(f"Masukkan inisial untuk {kat.title()} (contoh: MNM):\n").upper()
                if inisial in Sukiaman.values():
                    print("\033[31mInisial tersebut sudah digunakan! Gunakan inisial yang berbeda.\033[0m")
                elif len(inisial) == 0:
                    print("\033[31mInisial tidak boleh kosong!\033[0m")
                elif len(inisial)<3:
                    print("\033[31mInisal tidak boleh kurang dari 3!\033[0m")
                elif len(inisial)>3:
                    print("\033[31mInisial tidak boleh lebih dari 3!\033[0m")
                else:
                    break

            with Kategori.open("a",encoding='utf-8') as file_kat_append:
                file_kat_append.write(f"{kat}|{inisial}\n")

            Sukiaman[kat] = inisial
            print(f"\033[32m>> Kategori '{kat.title()}' berhasil disimpan!\033[0m")
    elif kat=="0":
        return
    elif kat not in Sukiaman:
        print("\033[31mKategori tidak valid/tidak terdaftar!\033[0m")
        return
    else:
        inisial = Sukiaman[kat]

    stok=spilstok("ADMIN")

    maks_id = 0
    if kat in stok:
        for existing_id in stok[kat].keys():
            try:
                angka = int(existing_id[len(inisial):])
                if angka > maks_id:
                    maks_id = angka
            except ValueError:
                pass

    eidi = f"{inisial}{maks_id + 1:03d}"
    print(f"\n\033[33mID Otomatis dibuat: {eidi}\033[0m")
    nam=""
    slesai=False
    for _, isin in stok.items():
        for _, lain in isin.items():
                    while slesai==False:
                        nam=input("Masukkan Nama Barangmu (Maksimal 22 karakter):\n").strip()
                        if  lain['Nama Barang']==nam:
                            print("\033[31mNama barang yang sama persis ditemukan, masukkan yang lain!:\033[0m")
                            continue
                        elif "|" in nam:
                            print("\033[31mTidak boleh terdapat '|' dalam nama barang\033[0m")
                            continue
                        elif len(nam)>22:
                            print("\033[31mNama Barang tidak boleh melebihi 22 karakter!\033[0m")
                            continue
                        else:
                            slesai=True
                            break
    stk=input("Masukkan Stok awal:\n").strip()
    while not stk.isdigit():
        stk=input("Masukkan angka yang valid!:\n").strip()
    hrgM=input("Masukkan harga modal (Per barang):\n").strip()
    while not hrgM.isdigit():
        hrgM=input("Masukkan angka yang valid!\n").strip()
    hrgM=int(hrgM)
    hrg=input("Masukkan harga jual:\n").strip()
    while not hrg.isdigit():
        hrg=input("masukkan angka yang valid!:\n").strip()
    hrg=int(hrg)
    stkm=input("Masukkan stok minimum:\n").strip()
    while not stkm.isdigit():
        stkm=input("Masukkan angka yang valid:\n").strip()
    stk=int(stk)
    kdl=input("Masukkan tanggal kedarluwarsa barang (Jika barang dapat kadarluwarsa. Jika tidak, Enter untuk melewati)\n").strip()
    if kdl=="":
        hasil=True
        kdl="-"
    else:
        hasil=tanggalcoy(kdl)
    while hasil is not True:
        if hasil=="!valid":
            kdl=input("Masukkan tanggal kedarluwarsa yang valid!\n").strip()
        elif hasil=="lewat":
            kdl=input("Tanggal yang Anda masukkan sudah lewat!\n").strip()
        elif hasil=="mepet":
            while True:
                bukan=input("Tanggal yang anda masukkan mepet, yakin ingin menambahkan? (Y/n)\n").strip().upper()
                if bukan=="Y" or bukan=="":
                    hasil=True
                    break
                elif bukan=="N":
                    kdl=input("Masukkan tanggal kedarluwarsa barang!\n").strip()
                    break
                else:
                    print("Masukkan input yang valid!")
        if hasil is not True:
            hasil=tanggalcoy(kdl)
    brcd=input("Daftarkan Barcode disini (Enter untuk melewati)\n").strip()
    while not brcd.isdigit():
        if brcd=="":
            brcd="-"
            break
        brcd=input("Hanya masukkan angka! (Enter untuk lewati)\n").strip()
    if kat not in stok:
        stok[kat]={}

    stok[kat][eidi]={
        'Nama Barang': nam,
        'Stok': stk,
        'Harga': hrg,
        'Stok Minimum': stkm,
        'Kondisi': 1,
        "Barcode":brcd
    }
    cadang.append({
        'ID':eidi,
        'Urut':1,
        'Tanggal':Posisi,
        'Ditambah':stk,
        'Harga Modal':hrgM,
        'Kedaluwarsa':kdl
    })
    iyakah=hrgM*stk
    simpanhari(modal=iyakah)
    simpancadang(cadang)
    simpanstok(stok)
    print(f"\033[32m{nam} berhasil ditambahkan!\033[0m")

def laporan(bulan):
    laporan_data = spillaporan()
    if bulan in laporan_data:
        hitung=0
        Jbarang=0
        barang=0
        total=0
        print(f"\n\033[33m==== LAPORAN PENJUALAN TANGGAL {bulan} ====\033[0m")
        for transaksi in laporan_data[bulan]:
            print()
            print("-"*40)
            print(f"Tanggal: {transaksi['Tanggal']}")
            print(f"Kasir: {transaksi['Kasir']}")
            print("Barang yang dibeli:")
            hitung += 1
            for item in transaksi['Barang yang dibeli']:
                for idb, detail in item.items():
                    print(f"\n  - {detail['Nama Barang']} (ID: {idb})")
                    print(f"    Jumlah: {detail['Jumlah dibeli']}")
                    print(f"    Harga Satuan: Rp {detail['Harga Satuan']:,.0f}".replace(",", "."))
                    print(f"    Subtotal: Rp {detail['Harga']:,.0f}".replace(",", "."))
                    Jbarang+=1
                    barang+=detail['Jumlah dibeli']
            print(f"\nTotal barang yang terjual: {transaksi['Total Terjual']}")
            print(f"Total transaksi: Rp {transaksi['Total Pembelian']:,.0f}".replace(",", "."))
            print(f"Uang Pembeli   : Rp {transaksi['Uang Pembeli']:,.0f}".replace(",","."))
            print(f"Kembalian      : Rp {transaksi['Kembalian']:,.0f}".replace(",","."))
            total += transaksi['Total Pembelian']
            print("-"*40)
        print("")
        print("="*40)
        print(f"Total Pembelian: Rp {total:,.0f}".replace(",", "."))
        print(f"Jumlah Transaksi: {hitung}")
        print(f"Jumlah Barang Terjual: {barang}")
        print(f"Jenis Barang Terjual: {Jbarang}")
        print("="*40)
    else:
        print(f"\033[31mTidak ada data laporan penjualan untuk tanggal {bulan}.\033[0m")

def simpanlaba(tanggal, laba_kotor, laba_bersih, barang):
    with Labanya.open('a', encoding='utf-8') as file:
        file.write(f"{tanggal} | {laba_kotor} | {laba_bersih} | {'#'.join(barang)}\n")

def laba(tanggal, Kondisi="",):
    laporan_data = spillaporan()
    if tanggal not in laporan_data:
        print(f"\033[31mTidak ada data penjualan untuk tanggal {tanggal}.\033[0m")
        return

    total_harga = 0
    total_modal = 0
    barang = []
    for transaksi in laporan_data[tanggal]:
        total_harga += transaksi['Total Pembelian']
        for item in transaksi['Barang yang dibeli']:
            for idb, detail in item.items():
                if idb not in barang:
                    barang.append(idb)
                total_modal += detail.get('Modal', 0)
    laba_kotor = total_harga - total_modal
    laba_bersih = total_harga - total_modal
    if Kondisi=="Lihat":
        print(f"\n\033[33m=========== PERHITUNGAN LABA {tanggal} ============\033[0m")
        print(f"Total Modal       : Rp {total_modal:,.0f}".replace(",", "."))
        print(f"Total Harga       : Rp {total_harga:,.0f}".replace(",", "."))
        print(f"Laba Kotor        : Rp {laba_kotor:,.0f}".replace(",", "."))
        print(f"Laba Bersih       : Rp {laba_bersih:,.0f}".replace(",", "."))
        return
    elif Kondisi=="Tulis":
        simpanlaba(tanggal, laba_kotor, laba_bersih, barang)

def diaktifkan():
    print("\n\033[33m== Pulihkan Barang ==\033[0m")
    cekdata = spilstok("EXC")
    tampilkan_barang(cekdata, "ADMIN", "DAFTAR BARANG UNTUK DIPULIHKAN")
    semua=spilstok("ADMIN")
    Aidibarang = input("Masukkan ID barang yang ingin dipulihkan:\n").upper()
    ditemukan = False
    for _,isikategori in cekdata.items():
        for Bradi, _ in isikategori.items():
            if Aidibarang == Bradi:
                for _, brobar in semua.items():
                    for brodi, brodit in brobar.items():
                        if Aidibarang == brodi:
                            brodit['Kondisi'] = 1
                            print(f"\033[32mBarang {Aidibarang} berhasil diaktifkan!\033[0m")
                            ditemukan = True
                break
        if ditemukan:
            break
    if not ditemukan:
        print("\033[31mID barang tidak ditemukan!\033[0m")
    elif ditemukan:
        simpanstok(semua)

def diaktifkanuser():
    while True:
        daftar=spiluser("Neg")
        semua=spiluser("Uni")
        tampilkan_user(daftar, "DAFTAR USER NONAKTIF SMK MART")
        aidi=input("Masukkan Aidi yang akan diaktifkan usernya!\n0 untuk keluar\n").strip()
        if aidi=="0":
            return
        yaitu=False
        for idi, lainnya in daftar.items():
            if aidi == idi:
                yaitu=True
                semua=spiluser("Uni")
                semua[idi]['Kondisi']="1"
                with User.open('w',encoding='utf-8') as file:
                    for idu, deta in semua.items():
                        file.writelines(f"{idu}|{deta['Username']}|{deta['Role']}|{deta['Password']}|{deta.get('Kondisi','0')}\n")
                break
        if yaitu==False:
            print("\033[31mAidi tidak ditemukan!\033[0m")
        elif yaitu:
            print("\033[32mUser berhasil dipulihkan!\033[0m")

def hapususer():
    while True:
        print("\n\033[33m== Hapus User ==\033[0m")
        aidi_hapus = input("Masukkan ID User yang akan dihapus\n0 untuk keluar\n").strip()
        if aidi_hapus=="0":
            return
        users = spiluser("Pos")
        berhasil=False
        for aidi in users.items():
            if aidi_hapus == aidi:
                semua=spiluser("Uni")
                semua[aidi]['Kondisi']="0"
                with User.open('w',encoding='utf-8') as file:
                    for id_u, det in semua.items():
                        file.writelines(f"{id_u}|{det['Username']}|{det['Role']}|{det['Password']}|{det.get('Kondisi', '1')}\n")
                berhasil=True
                break
        if berhasil==True:
            print("\033[32mUser berhasil dihapus dari sistem!\033[0m")
        elif berhasil==False:
            print("\033[31mID User tidak ditemukan!\033[0m")
def hitungbersih(idina, dibeli):
    cadang=cadangan()
    harini=datetime.now().date()
    asli=spilstok("ADMIN")
    urut=1
    hasil=[]
    udahFEFO=False
    total=0
    for _, ditel in asli.items():
        for idi in ditel:
            if idi==idina:
                for isi in cadang:
                    if isi['ID']==idina and isi['Kedaluwarsa']=="-":
                        if urut<isi['Urut']:
                            urut=isi['Urut']
                        if isi['ID']==idina and isi['Urut']==urut and dibeli>0 and isi['Ditambah']>0:
                            urut+=1
                            smntr=isi['Ditambah']
                            mdl=isi['Harga Modal']
                            if smntr<dibeli:
                                dambil=smntr
                                iniuntung=smntr*mdl
                                isi['Ditambah']=0
                                dibeli-=smntr
                            else:
                                dambil=dibeli
                                iniuntung=dibeli*mdl
                                isi['Ditambah']=smntr-dibeli
                                dibeli=0

                            hasil.append({
                                'ID':idina,
                                'Urut':isi['Urut'],
                                'Tanggal':isi['Tanggal'],
                                'Ditambah':dambil,
                                'Harga Modal':mdl,
                                'Kedaluwarsa':isi['Kedaluwarsa']
                            })
                            total+=iniuntung

                    elif isi['ID']==idina and isi['Kedaluwarsa']!="-" and not udahFEFO:
                        tanggalurut=[]
                        for hitem in cadang:
                            if hitem['Kedaluwarsa']!="-" and hitem['ID']==idina:
                                tanggal=datetime.strptime(hitem['Kedaluwarsa'], "%Y-%m-%d").date()
                            else:
                                tanggal=None
                            if tanggal:
                                sisahari=(tanggal-harini).days
                            else:
                                sisahari=0
                            if hitem['ID']==idina and hitem['Ditambah']>0 and sisahari>0 and tanggal not in tanggalurut:
                                tanggalurut.append(tanggal)
                        tanggalurut.sort()
                        for tanggalpilih in tanggalurut:
                            tanggalnya=tanggalpilih.strftime("%Y-%m-%d")

                            for isilagi in cadang:
                                if dibeli<=0:
                                    break

                                if isilagi['ID']==idina and isilagi['Kedaluwarsa']==tanggalnya and isilagi['Ditambah']>0:
                                    smntr=isilagi['Ditambah']
                                    mdl=isilagi['Harga Modal']

                                    if smntr<dibeli:
                                        dambil=smntr
                                        isilagi['Ditambah']=0
                                        dibeli-=smntr
                                    else:
                                        dambil=dibeli
                                        isilagi['Ditambah']=smntr-dibeli
                                        dibeli=0

                                    hasil.append({'ID':idina,'Urut':isilagi['Urut'],'Tanggal':isilagi['Tanggal'],'Ditambah':dambil,'Harga Modal':mdl,'Kedaluwarsa':isilagi['Kedaluwarsa']})
                                    total+=dambil*mdl

                            if dibeli<=0:
                                break
                        udahFEFO=True
    simpancadang(cadang)
    return total, hasil

def kurangibarang(Aidinya, dikurangi, alasan):
    datanya=spilstok("ADMIN")
    cadang=cadangan()
    ditel=None
    total=0

    for _, detailygy in datanya.items():
        for Idikan, detail in detailygy.items():
            if Idikan==Aidinya:
                ditel=detail
                break
        if ditel is not None:
            break
    if ditel is None:
        return "Blum"
    if ditel['Stok']<dikurangi:
        return "Gk cukup"

    # Pisahkan urutan bertanggal dan urutan tanpa tanggal
    batchtanggal=[]
    batchfifo=[]
    tersedia=0
    for isi in cadang:
        if isi['ID']==Aidinya and isi['Ditambah']>0:
            tersedia+=isi['Ditambah']
            if isi['Kedaluwarsa']=="-":
                batchfifo.append(isi)
            else:
                batchtanggal.append(isi)
    if tersedia<dikurangi:
        return "Gk cukup"

    batchtanggal.sort(key=lambda isi: (datetime.strptime(isi['Kedaluwarsa'], "%Y-%m-%d").date(), isi['Urut']))
    batchfifo.sort(key=lambda isi: isi['Urut'])

    batchbarang=batchtanggal+batchfifo
    sisa=dikurangi

    for isi in batchbarang:
        if sisa<=0:
            break

        if isi['Ditambah']<sisa:
            diambil=isi['Ditambah']
        else:
            diambil=sisa

        isi['Ditambah']-=diambil
        ditel['Stok']-=diambil
        sisa-=diambil
        if alasan=="rsk":
            total+=isi['Harga Modal']*diambil
    if sisa>0:
        return "Gk cukup"
    if alasan=="rsk":
        simpanhari(rusak=total)

    simpanstok(datanya)
    simpancadang(cadang)
    return "Dikurangi"
def bukahari():
    keluar=[]
    try:
        with Labahari.open('r', encoding='utf-8') as file:
            for line in file:
                parts=line.strip().split('|')
                thn=int(parts[0])
                bln=int(parts[1])
                tgl=int(parts[2])
                brs=int(parts[3])
                ktr=int(parts[4])
                rsk=int(parts[5])
                mdl=int(parts[6])

                keluar.append({
                    'Tahun':thn,
                    'Bulan':bln,
                    'Tanggal':tgl,
                    'Laba Bersih':brs,
                    'Laba Kotor':ktr,
                    'Rugi Rusak':rsk,
                    'Modal':mdl
                })
    except FileNotFoundError:
        print("\033[31mFile tidak ditemukan!\033[0m")
    return keluar

def simpanhari(bersih=0, kotor=0, rusak=0, modal=0):
    w = datetime.now()
    tgl = w.strftime("%Y|%m|%d")
    data = bukahari()
    ditemukan = False
    kotorD=0

    for isi in data:
        tgllama = (
            f"{isi['Tahun']}|"
            f"{isi['Bulan']:02d}|"
            f"{isi['Tanggal']:02d}"
        )

        if tgllama == tgl:
            if kotor>0:
                isi['Laba Kotor']+=kotor
                isi['Laba Bersih']+=kotor
            if rusak>0:
                isi['Rugi Rusak']+=rusak
                isi['Laba Bersih']-=rusak
            if modal>0:
                isi['Modal']+=modal
                isi['Laba Bersih']-=modal
            ditemukan = True
            break

    if not ditemukan:
        if bersih <= 0:
            bersih = kotor - rusak - modal
        tahun, bulan, tanggal = tgl.split("|")
        data.append({
            'Tahun': int(tahun),
            'Bulan': int(bulan),
            'Tanggal': int(tanggal),
            'Laba Bersih': bersih,
            'Laba Kotor': kotor,
            'Rugi Rusak': rusak,
            'Modal': modal
        })

    with Labahari.open('w', encoding='utf-8') as file:
        for isi in data:
            file.write(
                f"{isi['Tahun']}|{isi['Bulan']:02d}|{isi['Tanggal']:02d}|"
                f"{isi['Laba Bersih']}|{isi['Laba Kotor']}|"
                f"{isi['Rugi Rusak']}|{isi['Modal']}\n"
            )

def hapuskeranjang(ygdihapus, IDdihapus, rincian):
    cek=spilstok("ADMIN")
    itulah=cadangan()
    barang=None

    # Cari barang di stok
    for _, ise in cek.items():
        for idi, iye in ise.items():
            if IDdihapus==idi:
                #Tangkap kalo udh ketemu
                barang=iye
                break
        if barang is not None:
            break

    if barang is None or ygdihapus<=0:
        return False

    # Salin rincian biar keranjang asli tetep utuh
    rincianbaru=[]
    for data in rincian:
        rincianbaru.append(data.copy())

    sisa=ygdihapus

    # Mulai dari yang paling akhir
    for nomor in range(len(rincian)-1, -1, -1):
        data=rincian[nomor]

        if data['ID']!=IDdihapus or data['Ditambah']<=0 or sisa<=0:
            continue

        if data['Ditambah']<sisa:
            dikembalikan=data['Ditambah']
        else:
            dikembalikan=sisa

        # Kembalikan stok ke batch asal
        ditemukan=False
        for isi in itulah:
            if isi['ID']==data['ID'] and isi['Urut']==data['Urut']:
                isi['Ditambah']+=dikembalikan
                ditemukan=True
                break

        if ditemukan==False:
            return False

        # Kurangi rincian keranjang
        rincianbaru[nomor]['Ditambah']-=dikembalikan
        if rincianbaru[nomor]['Ditambah']==0:
            del rincianbaru[nomor]

        sisa-=dikembalikan

    if sisa>0:
        return False

    # Simpan salinan file lama untuk jaga-jaga
    try:
        Stoklam=Stok.read_text(encoding='utf-8')
        Cadlam=Ditelstok.read_text(encoding='utf-8')
    except OSError:
        return False

    barang['Stok']+=ygdihapus

    try:
        simpancadang(itulah)
        simpanstok(cek)
    except OSError:
        try:
            Stok.write_text(Stoklam, encoding='utf-8')
            Ditelstok.write_text(Cadlam, encoding='utf-8')
        except OSError:
            print("\033[31mPeringatan: Gagal memulihkan file stok!\033[0m")
        return False

    # Terapkan rincian baru ke keranjang setelah penyimpanan berhasil
    rincian[:]=rincianbaru
    return True

def Pewe(prompt="Password : "):
    print(prompt, end="", flush=True)
    password = ""
    while True:
        karakter = msvcrt.getwch()
        if karakter == "\r":
            print()
            break
        elif karakter == "\b":
            if len(password) > 0:
                password = password[:-1]
                print("\b \b", end="", flush=True)
        elif karakter in ("\x00", "\xe0"):
            msvcrt.getwch()
        else:
            password += karakter
            print("*", end="", flush=True)
    return password

def edituser(idi):
    daftar0=spiluser("Uni")
    for aidi,ini in daftar0.items():
        if aidi==idi:
            print("\033[32mID User ditemukan!\033[0m")
            mP=Pewe("\nMasukkan Password akun tujuan untuk memverifikasi bahwa ini memang Anda atau Anda memang diminta mengganti!\n").strip()
            vf=cekdulu(idi, mP)
            if vf=="Aman":
                pass
            elif vf=="":
                print("\033[31mMaaf, Password tidak diterima.\033[0m")
            if vf=="Aman":
                while True:
                    daftar=spiluser('Uni')
                    hal1=input("\n1  : Ubah Username\n2  : Ubah Password\n3  : Ubah Role\n0  : Kembali\n\n").strip()
                    match hal1:
                        case "1":
                            while True:
                                uAman=True
                                uname1=input("Ubah Username menjadi apa? (Tidak boleh mengandung spasi dan '|')\n").strip()
                                while " " in uname1 or "\t" in uname1 or "|" in uname1:
                                    if " " in uname1 or "\t" in uname1:
                                        uname1=input("Username tidak boleh berisi spasi!\n")
                                    if "|" in uname1:
                                        uname1=input("Username tidak boleh berisi '|'\n")
                                for id_u, itu1 in daftar.items():
                                    if itu1['Username']==uname1 and id_u!=aidi:
                                        print("\033[31mUsername tersebut telah digunakan!\033[0m")
                                        uAman=False
                                        break
                                if uAman:
                                    daftar[aidi] = {
                                        "Username": uname1,
                                        "Role": ini['Role'],
                                        "Password": ini['Password'],
                                        "Kondisi": ini.get('Kondisi', '1')
                                    }

                                    with User.open('w',encoding='utf-8') as file:
                                        for id_u, det in daftar.items():
                                            file.writelines(f"{id_u}|{det['Username']}|{det['Role']}|{det['Password']}|{det.get('Kondisi', '1')}\n")
                                    print("\033[32mPerubahan Username disimpan!\033[0m")
                                    break
                        case "2":
                            while True:
                                pwd1=input("Ubah Password menjadi apa? (Tidak boleh mengandung spasi dan '|')\n").strip()
                                while " " in pwd1 or "\t" in pwd1 or "|" in pwd1:
                                    if " " in pwd1 or "\t" in pwd1:
                                        pwd1=input("Password tidak boleh berisi spasi!\n")
                                    if "|" in pwd1:
                                        pwd1=input("Password tidak boleh berisi '|'\n")
                                daftar[aidi] = {
                                    "Username": ini['Username'],
                                    "Role": ini['Role'],
                                    "Password": hashPewe(pwd1),
                                    "Kondisi": ini.get('Kondisi', '1')
                                }

                                with User.open('w',encoding='utf-8') as file:
                                    for id_u, det in daftar.items():
                                        file.writelines(f"{id_u}|{det['Username']}|{det['Role']}|{det['Password']}|{det.get('Kondisi', '1')}\n")
                                print("\033[32mPerubahan Password disimpan!\033[0m")
                                break

                        case "3":
                            while True:
                                uAman=False
                                role1=input("Ubah Role menjadi apa? (Admin/Kasir/Pengelola Gudang)\n").strip().upper()
                                match role1:
                                    case "ADMIN":
                                        uAman=True
                                        break
                                    case "KASIR":
                                        uAman=True
                                        break
                                    case "PENGELOLA GUDANG":
                                        uAman=True
                                        break
                                    case _:
                                        print("\033[31mMasukkan salah satu yang tepat!\033[0m")
                            if uAman:
                                daftar[aidi] = {
                                    "Username": ini['Username'],
                                    "Role": role1,
                                    "Password": ini['Password'],
                                    "Kondisi": ini.get('Kondisi', '1')
                                }

                                with User.open('w',encoding='utf-8') as file:
                                    for id_u, det in daftar.items():
                                        file.writelines(f"{id_u}|{det['Username']}|{det['Role']}|{det['Password']}|{det.get('Kondisi', '1')}\n")
                                print("\033[32mPerubahan Role disimpan!\033[0m")
                                break
                        case "0":
                            return
                        case _:
                            print("\033[31mMasukkan input yang valid!\033[0m")

def cekdulu(idicek, passwordcek):
    loginkan = spiluser("Uni")
    kondisilogin = ""

    for aidi, detailuser in loginkan.items():
        cocok, _ = cekPewe(
            passwordcek, detailuser['Password']
        )

        if aidi == idicek and cocok:
            if detailuser['Kondisi'] == "0":
                while True:
                    print("\033[33mAkun ini sedang dinonaktifkan, ingin tetap lanjut? (Y/n)\033[0m")
                    jawab=input().strip().upper()
                    if jawab=="Y" or "":
                        kondisilogin="Aman"
                        break
                    elif jawab=="N":
                        break
                    else:
                        print("\033[31mMasukkan input yang valid!\033[0m")
            else:
                kondisilogin="Aman"
            break

    return kondisilogin

def miriplaba(awal, akhir):
    cek=bukahari()
    smuabersih=0
    smuakotor=0
    smuarugi=0
    smuamodal=0

    for iyakah in cek:
        asli=f"{iyakah['Tahun']}-{iyakah['Bulan']:02d}-{iyakah['Tanggal']:02d}"
        if awal<=asli<=akhir:
            smuabersih+=iyakah['Laba Bersih']
            smuakotor+=iyakah['Laba Kotor']
            smuarugi+=iyakah['Rugi Rusak']
            smuamodal+=iyakah['Modal']
    print(f"\n\033[33m=========== RINGKASAN LABA {awal} s.d. {akhir} ===========\033[0m")
    print(f"Total Modal       : Rp {smuamodal:,.0f}".replace(",", "."))
    print(f"Total Laba Kotor : Rp {smuakotor:,.0f}".replace(",", "."))
    print(f"Total Rugi Rusak  : Rp {smuarugi:,.0f}".replace(",", "."))
    print(f"Total Laba Bersih : Rp {smuabersih:,.0f}".replace(",", "."))
    print("=" * 55)

def tanggalcoy(cek):
    try:
        tanggal=datetime.strptime(cek, "%Y-%m-%d")
        if tanggal.strftime("%Y-%m-%d")!=cek:
            return "!valid"
        harini=datetime.now().date()
        if tanggal.date()<=harini:
            return "lewat"
        else:
            return True
    except ValueError:
        return "!valid"
