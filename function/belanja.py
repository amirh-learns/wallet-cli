from time import sleep

from typing_extensions import List

from getter.data import baca_data_wallet, dapatkan_saldo, simpan_data_wallet
from model.item_belanja import ItemBelanja
from utils.formatter.rupiah import rupiah

def tampilkan_daftar_barang(data_belanja: list[ItemBelanja]):
    print("====== DAFTAR BARANG ======\n")

    for i, item in enumerate(data_belanja, start=1):
        print(f"[{i}]. {item.nama} {rupiah(item.harga)}" )

    print("\n===========================")

def belanja(data_belanja: List[ItemBelanja]):
    data = baca_data_wallet()
    saldo = data["saldo"]
    total = 0

    tampilkan_daftar_barang(data_belanja)

    daftar_belanja: list[ItemBelanja] = []
    count = 1

    while True:

        print(f"Saldo Kamu: {rupiah(saldo)}")

        print(f"Barang {count} yang ingin dibeli (1–{len(data_belanja)})\n")

        print("Tekan 'E' untuk konfirmasi / keluar.\n")

        pilihan_belanja = input("> ")

        if pilihan_belanja.isdigit():
            indeks = int(pilihan_belanja) - 1
            tampilkan_daftar_barang(data_belanja)

            if 0 <= indeks <= len(data_belanja):

                count += 1
                daftar_belanja.append(data_belanja[int(indeks)])

                print("====== Barang dibeli ======\n")

                for i, barang in enumerate(daftar_belanja, start=1):
                    print(f"[{i}]. {barang.nama} {rupiah(barang.harga)}")
                    total = sum(barang.harga for barang in daftar_belanja)

                print(f"\nTotal harga: {rupiah(total)}")

                print("\n===========================")

        else:
            if pilihan_belanja.lower() == "e":
                if not daftar_belanja:
                    print("Kamu membatalkan belanja.\n")
                    return

                if saldo >= total:
                    data["saldo"] = saldo - total

                    simpan_data_wallet(data)

                    print(f"\nPembayaran berhasil!(- {rupiah(total)})\nSisa saldo: {rupiah(dapatkan_saldo())}")
                    break
                else:
                    print(f"Saldo kamu tidak mencukupi untuk belanja (Kurang {rupiah(total - saldo)})\n")
                    daftar_belanja = []
    # print("========================================")
    # print("List belanja: ")

    # for item in data_belanja:
    #     subtotal = item.harga * item.kuantitas

    #     total += subtotal

    #     print(f"\t- {item.nama} ({rupiah(item.harga)}) * {item.kuantitas} = {rupiah(subtotal)}")

    # print(f"\nTotal belanja: {rupiah(total)}")
    # print("========================================\n")

    # print(f"Saldo: {rupiah(saldo)}")
    # konfirmasi = input("Konfirmasi pembayaran? (y/n) > ")
    # pilihan = str(konfirmasi).lower()

    # if ("y" in pilihan[0] and pilihan != None ):
    #     print("Memproses...")
    #     sleep(0.5)

    #     if (saldo >= total):
    #         data["saldo"] = saldo - total

    #         simpan_data_wallet(data)

    #         print(f"Pembayaran berhasil!(- {rupiah(total)})\nSisa saldo: {rupiah(dapatkan_saldo())}")
    #         return
    #     elif (saldo < total):
    #         print(f"Pembayaran gagal, saldo tidak cukup (Kurang {rupiah(total - saldo)})")
