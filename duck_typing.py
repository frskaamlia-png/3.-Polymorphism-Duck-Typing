class Laptop:
    def nyalakan(self):
        return "Laptop menyala, sistem operasi booting..."


class Smartphone:
    def nyalakan(self):
        return "Smartphone menyala, layar kunci tampil..."


# ===== (b) Fungsi tes_nyala(obj) yang memanggil nyalakan() =====
# Fungsi ini tidak peduli tipe objeknya, asal punya method nyalakan()
def tes_nyala(obj):
    print(obj.nyalakan())


# ===== (c) Demonstrasi duck typing untuk kedua objek =====
laptop = Laptop()
hp = Smartphone()

tes_nyala(laptop)
tes_nyala(hp)