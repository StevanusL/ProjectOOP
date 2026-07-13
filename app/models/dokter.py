from app.models.person import Person

class Dokter(Person):
    def __init__(self, id_dokter, nama, alamat, spesialis, biaya):
        super().__init__(nama, alamat)
        
        self.__id_dokter = id_dokter
        self.__spesialis = spesialis
        self.__biaya = biaya

    def get_id_dokter(self):
        return self.__id_dokter

    def get_spesialis(self):
        return self.__spesialis

    def get_biaya(self):
        return self.__biaya

    def get_info(self):
        return f"[DOKTER] ID: {self.__id_dokter} | Nama: {self.nama} | Spesialis: {self.__spesialis}"