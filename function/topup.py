from time import sleep

from getter.data import baca_data_wallet, dapatkan_saldo, simpan_data_wallet
from utils.formatter.rupiah import rupiah


def topup():
    data = baca_data_wallet()
    saldo = data["saldo"]

    print("Berapa nominal top up yang diinginkan?")
    nominal = int(input("> "))

    if (nominal <= 0):

        print("Nominal tidak valid. Masukkan angka di atas 0.")
        return

    print("Memproses...")
    sleep(0.5)

    data["saldo"] = saldo + nominal

    simpan_data_wallet(data)

    print(f"Topup berhasil!\nSaldo sekarang: {rupiah(dapatkan_saldo())}")
