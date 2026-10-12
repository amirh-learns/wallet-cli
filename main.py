from function.belanja import belanja
from function.topup import topup
from getter.data import baca_data_wallet, tampilkan_data_wallet
from model.item_belanja import ItemBelanja
from utils.formatter.rupiah import rupiah


def main():

    if not baca_data_wallet():
        return

    print(f"Halo, {baca_data_wallet()["nama_orang"]}, mau ngapain nich?")
    print(f"Saldo kamu: {rupiah(baca_data_wallet()["saldo"])}")

    data = [
        ItemBelanja(nama="Apel", harga=5000, kuantitas=1, kategori="buah"),
        ItemBelanja(nama="Jeruk", harga=6000, kuantitas=2, kategori="buah"),
        ItemBelanja(nama="Nanas", harga=7000, kuantitas=3, kategori="buah"),
        ItemBelanja(nama="Semangka", harga=8000, kuantitas=4, kategori="buah"),
        ItemBelanja(nama="Kedondong", harga=9000, kuantitas=5, kategori="buah"),
        ItemBelanja(nama="Durian", harga=10000, kuantitas=6, kategori="buah"),
        ItemBelanja(nama="Manggis", harga=11000, kuantitas=7, kategori="buah"),
        ItemBelanja(nama="Kiwi", harga=12000, kuantitas=8, kategori="buah"),
        ItemBelanja(nama="Toyota", harga=15999999, kuantitas=1, kategori="mobil"),
        ItemBelanja(nama="Yamaha", harga=21999999, kuantitas=2, kategori="mobil"),
        ItemBelanja(nama="Astra", harga=9999999, kuantitas=3, kategori="mobil"),
    ]

    print("- TOPUP [1]")
    print("- Belanja [2]")
    print("- Lihat Data [3]")

    pilihan = int(input("> "))

    if (pilihan == 1):
        topup()
    elif (pilihan == 2):
        belanja(data)
    elif (pilihan == 3):
        tampilkan_data_wallet()
    else:
        print("Tidak ada di pilihan.")

main()
