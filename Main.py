import sys

import Admin
import Gudang
import Kasir
import KerjaDatabase
import os;os.system("")


def Login(tanda=False):
    gagal=0
    batas=5
    KerjaDatabase.bersihkan_layar()
    print("\033[33m===========================================================================\033[0m")
    print("                         Selamat Datang di SMK MART              ")
    print("\033[33m===========================================================================\033[0m")
    while True:
        if tanda:
            username="Admin"
        else:
            print("\nMasukkan Username Anda:\n")
            username=input()
        if tanda:
            password="Admin"
        else:
            password = KerjaDatabase.Pewe("\nMasukkan Password Anda\n")
        validasiuser=KerjaDatabase.login(username,password)
        if validasiuser =="YaAdmin" :
            KerjaDatabase.bersihkan_layar()
            Admin.punyaadmin(username, "ADMIN", tanda2=tanda)
        elif validasiuser=="YaKasir":
            KerjaDatabase.bersihkan_layar()
            Kasir.Kasirnya("KASIR", username)
        elif validasiuser=="YaGudang":
            KerjaDatabase.bersihkan_layar()
            Gudang.Gudangnya(username, "PENGELOLA GUDANG")
        else:
            print("\033[31mUsername, Password, atau Role Anda tidak valid!\033[0m")
            gagal+=1
            if gagal==batas:
                print("\n\033[91mTerlalu banyak percobaan gagal! Anda dikeluarkan dari program\033[0m")
                sys.exit()
            else:
                print(f"Kesempatan login tersisa \033[31m{batas-gagal}\033[0m kali lagi!")

if __name__ == "__main__":
    ketiga=False
    pertama=KerjaDatabase.frstrun()
    kedua=KerjaDatabase.secrun()
    KerjaDatabase.startup()
    if pertama and kedua:
        ketiga=True
        KerjaDatabase.tulisflag()
    Login(ketiga)
