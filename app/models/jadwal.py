class Jadwal:
    def __init__(self, id_jadwal, objek_pasien, objek_dokter, waktu):
        self.__id_jadwal = id_jadwal
        
        self.__pasien = objek_pasien  
        self.__dokter = objek_dokter
        self.__waktu = waktu
        self.status_bayar = "Belum Lunas"

    def get_id_jadwal(self):
        return self.__id_jadwal

    def get_detail_jadwal(self):
        return {
            "id": self.__id_jadwal,
            "waktu": self.__waktu,
            "pasien": self.__pasien.nama,
            "id_pasien": self.__pasien.get_id_pasien(), 
            "keluhan": self.__pasien.get_keluhan(),     
            "dokter": self.__dokter.nama,
            "biaya": self.__dokter.get_biaya(),
            "status": self.status_bayar
        }