from dataclasses import dataclass


@dataclass
class ItemBelanja:
    nama: str
    kuantitas: int
    harga: int
    kategori: str
