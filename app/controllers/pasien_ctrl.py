from core.controller import Controller
from app.models.pasien import Pasien

class PasienController(Controller):
    def __init__(self):
        self.daftar_pasien = []

    def index(self):
        """Tampilkan Semua Pasien"""
        if not self.daftar_pasien:
            self.render("Data Pasien Klinik Santiago", "Belum ada pasien terdaftar.")
        else:
            data_tampilan = [p.get_info() for p in self.daftar_pasien]
            self.render("Data Pasien Klinik Santiago", data_tampilan)

    def store(self, id_pasien, nama, alamat, keluhan):
        """Fitur: Tambah Data Pasien """
        baru = Pasien(id_pasien, nama, alamat, keluhan)
        self.daftar_pasien.append(baru)
        print(f"[SUCCESS] Pasien {nama} berhasil didaftarkan.")
        return baru 

    def update_keluhan(self, id_pasien, keluhan_baru):
        """Fitur: Update Data (Encapsulation) """
        for p in self.daftar_pasien:
            if p.get_id_pasien() == id_pasien:
                p.set_keluhan(keluhan_baru)
                print(f"[SUCCESS] Keluhan pasien ID {id_pasien} telah diperbarui.")
                return
        print(f"[ERROR] Pasien ID {id_pasien} tidak ditemukan.")
    
    def get_by_id(self, id_pasien):
        """Fitur Saran 2: Mencari satu pasien spesifik berdasarkan ID"""
        for p in self.daftar_pasien:
            if p.id_pasien == id_pasien:
                return p
        return None