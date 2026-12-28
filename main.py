from function.belanja import belanja
from function.topup import topup
from getter.data import baca_data_wallet, tampilkan_data_wallet
from model.item_belanja import ItemBelanja
from model.menu import Menu
from utils.formatter.rupiah import rupiah


def main():

    if not baca_data_wallet():
        return

    print(f"Halo, {baca_data_wallet()["nama_orang"]}, mau ngapain nich?\n")
    print(f"Saldo kamu: {rupiah(baca_data_wallet()["saldo"])}")

    daftar_menu = [
        ItemBelanja(nama="Apel", harga=5000, kategori="buah"),
        ItemBelanja(nama="Jeruk", harga=6000, kategori="buah"),
        ItemBelanja(nama="Nanas", harga=7000, kategori="buah"),
        ItemBelanja(nama="Semangka", harga=8000, kategori="buah"),
        ItemBelanja(nama="Kedondong", harga=9000, kategori="buah"),
        ItemBelanja(nama="Durian", harga=10000, kategori="buah"),
        ItemBelanja(nama="Manggis", harga=11000, kategori="buah"),
        ItemBelanja(nama="Kiwi", harga=12000, kategori="buah"),
        ItemBelanja(nama="Toyota", harga=15999999, kategori="mobil"),
        ItemBelanja(nama="Yamaha", harga=21999999, kategori="mobil"),
        ItemBelanja(nama="Astra", harga=9999999, kategori="mobil"),
    ]

    fitur: list[Menu] = [
        Menu(id="topup", label="Top Up", fungsi=topup),
        Menu(id="transfer", label="Transfer", fungsi=tampilkan_data_wallet),
        Menu(id="belanja", label="Belanja", fungsi=lambda: belanja(daftar_menu)),
        Menu(id="data", label="Baca Data Wallet", fungsi=tampilkan_data_wallet),
    ]

    while True:
        print("\n====== MENU UTAMA ======\n")
        for i, menu in enumerate(fitur, start=1):

            print(f"[{i}]. {menu.label.strip()} ({menu.id})")

        print(f"[{len(fitur) + 1}]. Keluar Program (exit)")
        print("\n========================")

        pilihan = (input("> "))


        ditemukan = False

        if pilihan.isdigit():
            indeks = int(pilihan) - 1

            if indeks == len(fitur):
                print("Keluar dari program.")
                break

            if 0 <= indeks <= len(fitur):
                fitur[indeks].fungsi()
                ditemukan = True
        else:
            if pilihan.lower() == "exit":
                break

            for item in fitur:
                if item.id.lower() == pilihan:
                    item.fungsi()
                    ditemukan = True
                    break

        if not ditemukan:
            print("Menu tidak ditemukan.")


main()
