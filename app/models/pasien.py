from app.models.person import Person

class Pasien(Person):
    def __init__(self, id_pasien, nama, alamat, keluhan):
        super().__init__(nama, alamat)
        
        self.__id_pasien = id_pasien
        self.__keluhan = keluhan

    def get_id_pasien(self):
        return self.__id_pasien

    def get_keluhan(self):
        return self.__keluhan

    def set_keluhan(self, keluhan_baru):
        if keluhan_baru != "":
            self.__keluhan = keluhan_baru

    def get_info(self):
        return f"[PASIEN] ID: {self.__id_pasien} | Nama: {self.nama} | Keluhan: {self.__keluhan}"