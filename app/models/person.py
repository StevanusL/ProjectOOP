class Person:
    def __init__(self, nama, alamat):
        self.nama = nama
        self.alamat = alamat

    def get_info(self):
        return f"Nama: {self.nama} | Alamat: {self.alamat}"