from core.controller import Controller
from app.models.jadwal import Jadwal
from app.views.klinik_view import KlinikView

class JadwalController(Controller):
    def __init__(self):
        self.daftar_jadwal = []
        self.counter_id = 1

    def index(self):
        """Menampilkan semua jadwal dengan tampilan tabel yang rapi"""
        if not self.daftar_jadwal:
            self.render("Daftar Jadwal Klinik Santiago", "Belum ada jadwal hari ini.")
        else:
            data_tampilan = [j.get_detail_jadwal() for j in self.daftar_jadwal]
            
            print(f"\n[ SYSTEM : RENDERING DAFTAR JADWAL KLINIK SANTIAGO ]")
            KlinikView.tampilkan_tabel_jadwal(data_tampilan)

    def create(self, objek_pasien, objek_dokter, waktu):
        """Fitur Tambah Data: Menghubungkan Pasien dan Dokter [cite: 78, 82]"""
        new_jadwal = Jadwal(self.counter_id, objek_pasien, objek_dokter, waktu)
        self.daftar_jadwal.append(new_jadwal)
        self.counter_id += 1
        print(f"[SUCCESS] Jadwal untuk {objek_pasien.nama} berhasil ditambahkan.")

    def delete(self, id_jadwal):
        """Fitur Hapus Data """
        found = False
        for i, j in enumerate(self.daftar_jadwal):
            if j.get_id_jadwal() == id_jadwal: 
                del self.daftar_jadwal[i]
                found = True
                print(f"[SUCCESS] Jadwal ID {id_jadwal} telah dihapus.")
                break
        
        if not found:
            print(f"[ERROR] Jadwal dengan ID {id_jadwal} tidak ditemukan.")
    
    def get_pendapatan_per_hari(self, hari):
        total = 0
        for j in self.daftar_jadwal:
            detail = j.get_detail_jadwal()
            if hari in detail['waktu']:
                total += detail['biaya']
        return total

    def get_total_mingguan(self):
        total = sum(j.get_detail_jadwal()['biaya'] for j in self.daftar_jadwal)
        return total
    
    def set_lunas(self, id_jadwal):
        """Fitur: Mengubah status menjadi Lunas"""
        found = False
        for j in self.daftar_jadwal:
            if j.get_id_jadwal() == id_jadwal:
                j.status_bayar = "Lunas"
                found = True
                print(f"[SUCCESS] Pembayaran Jadwal ID {id_jadwal} diverifikasi: LUNAS")
                break
        if not found:
             print(f"[ERROR] Gagal bayar: Jadwal ID {id_jadwal} tidak ditemukan.")