class AlatMusik:  # parent class
    def __init__(self, nama, bahan):
        self.nama = nama
        self.bahan = bahan

    def info(self):
        print(f"Nama: {self.nama}, Bahan: {self.bahan}")

    def dimainkan(self):
        print(f"{self.nama} sedang dimainkan")


class Gitar(AlatMusik):  # child class
    def __init__(self, nama, bahan, jumlah_senar):
        super().__init__(nama, bahan)
        self.jumlah_senar = jumlah_senar

    def petik(self):
        print(f"{self.nama} berbunyi Jreng!")

    def dimainkan(self):  # method overriding
        super().dimainkan()
        print(f"{self.nama} dipetik dengan {self.jumlah_senar} senar")


class Drum(AlatMusik):  # child class
    def pukul(self):
        print(f"{self.nama} berbunyi Dum Tak!")


gitar = Gitar("Gitar Akustik", "Kayu", 6)
drum = Drum("Drum Set", "Kayu dan Logam")

gitar.info()
gitar.petik()
gitar.dimainkan()

print("-" * 30)

drum.info()
drum.pukul()
drum.dimainkan()