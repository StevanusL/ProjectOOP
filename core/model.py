class Model:
    def __init__(self):
        """
        Inisialisasi dasar untuk semua model.
        Kita gunakan list untuk mensimulasikan tabel database sederhana.
        Semua model anak (Pasien, Dokter, Jadwal) akan mewarisi storage ini.
        """
        self.data_list = []
        
    def save(self, obj):
        """Fungsi umum untuk menyimpan data ke list (Create)"""
        self.data_list.append(obj)
        return True

    def get_all(self):
        """Fungsi umum untuk mengambil semua data (Read)"""
        return self.data_list