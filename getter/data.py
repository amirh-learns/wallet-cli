import json
import os

from typing_extensions import Any, Dict

from utils.formatter.rupiah import rupiah

def dapatkan_lokasi_data():
    return "data/dana.json"

def baca_data_wallet():
    if not os.path.exists(dapatkan_lokasi_data()):
        print("Tidak ada data")

    with open(dapatkan_lokasi_data(), "r") as file:
        return json.load(file)

def simpan_data_wallet(data):
    with open(dapatkan_lokasi_data(), "w") as file:
        return json.dump(data, file, indent=4)

def tampilkan_data_wallet():
    wallet: Dict[str, Any] = baca_data_wallet()

    panjang_tinggi = max(len(k) for k in wallet)

    for k,v in wallet.items():
        print(f"{k.replace("_", " ").title():<{panjang_tinggi}} : {v}")

def dapatkan_saldo():
    return baca_data_wallet()["saldo"]
