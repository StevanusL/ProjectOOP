from app.views.layout import Layout
from routes import routes
from core.app import App
from app.controllers.pasien_ctrl import PasienController
from app.controllers.jadwal_ctrl import JadwalController
from app.models.dokter import Dokter

def main():
    Layout.header()
    klinik_app = App(routes)
    p_ctrl = PasienController()
    j_ctrl = JadwalController()

    dr1 = Dokter("D01", "dr. Tirta", "Politeknik", "Umum", 50000)
    dr2 = Dokter("D02", "dr. Gia", "Malalayang", "Spesialis Jantung", 300000)
    dr3 = Dokter("D03", "dr. Lantang", "Mahakeret", "Spesialis Bedah mulut", 150000)

    p1 = p_ctrl.store("P01", "Welt Young", "Tomohon", "Demam")
    p2 = p_ctrl.store("P02", "Kiana Kaslana", "Tondano", "Nyeri Dada")
    p3 = p_ctrl.store("P03", "Budi Santoso", "Bitung", "Sakit Gigi")
    p4 = p_ctrl.store("P04", "Siti Aminah", "Airmadidi", "Flu")
    p5 = p_ctrl.store("P05", "John Doe", "Manado", "Check Up")
    p6 = p_ctrl.store("P06", "Jane Doe", "Tomohon", "Asma")
    p7 = p_ctrl.store("P07", "Rudi Hermawan", "Minahasa", "Pusing")
    p8 = p_ctrl.store("P08", "Dewi Lestari", "Makasar", "Alergi")

    p_ctrl.update_keluhan("P01", "Demam Tinggi & Batuk")

    p_ctrl.index()

    j_ctrl.create(p1, dr1, "Senin, 08:00")  
    j_ctrl.create(p4, dr1, "Senin, 09:00")  
    j_ctrl.create(p7, dr1, "Senin, 10:00")  
    j_ctrl.create(p2, dr2, "Selasa, 13:00") 
    j_ctrl.create(p3, dr3, "Rabu, 10:00")    
    j_ctrl.create(p5, dr1, "Kamis, 08:00")  
    j_ctrl.create(p6, dr1, "Jumat, 08:00")  
    j_ctrl.create(p8, dr1, "Jumat, 09:00")  

    j_ctrl.index()

    print("\n[ Simulasi Pembatalan Jadwal ID 1 ]")
    j_ctrl.delete(1)

    j_ctrl.index()

    Layout.footer()

if __name__ == "__main__":
    main()