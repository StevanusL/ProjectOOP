from flask import Flask, render_template, redirect, url_for # Tambahkan redirect & url_for
from app.controllers.pasien_ctrl import PasienController
from app.controllers.jadwal_ctrl import JadwalController
from app.models.dokter import Dokter

app = Flask(__name__, 
            template_folder='Interface', 
            static_folder='Styling')

p_ctrl = PasienController()
j_ctrl = JadwalController()

p1 = p_ctrl.store("P01", "Welt Young", "Tomohon", "Demam")
p2 = p_ctrl.store("P02", "Kiana Kaslana", "Tondano", "Nyeri Dada")
p3 = p_ctrl.store("P03", "Budi Santoso", "Bitung", "Sakit Gigi")
p4 = p_ctrl.store("P04", "Siti Aminah", "Airmadidi", "Flu")
p5 = p_ctrl.store("P05", "John Doe", "Manado", "Check Up")
p6 = p_ctrl.store("P06", "Jane Doe", "Tomohon", "Asma")
p7 = p_ctrl.store("P07", "Rudi Hermawan", "Minahasa", "Pusing")
p8 = p_ctrl.store("P08", "Dewi Lestari", "Makasar", "Alergi")

dr1 = Dokter("D01", "dr. Tirta", "Politeknik", "Umum", 50000)
dr2 = Dokter("D02", "dr. Gia", "Malalayang", "Spesialis Jantung", 300000)
dr3 = Dokter("D03", "dr. Lantang", "Mahakeret", "Spesialis Bedah mulut", 150000)

j_ctrl.create(p1, dr1, "Senin, 08:00")
j_ctrl.create(p2, dr1, "Selasa, 08:00")
j_ctrl.create(p3, dr1, "Rabu, 08:00")
j_ctrl.create(p4, dr3, "Rabu, 13:00")
j_ctrl.create(p5, dr1, "Kamis, 08:00")
j_ctrl.create(p6, dr1, "Jumat, 08:00")
j_ctrl.create(p7, dr2, "Jumat, 10:00")

@app.route('/')
def index():
    """Halaman Dashboard Utama"""
    j_ctrl.set_lunas(1)
    
    data_jadwal = [j.get_detail_jadwal() for j in j_ctrl.daftar_jadwal]
    laporan = {
        "senin": j_ctrl.get_pendapatan_per_hari("Senin"),
        "selasa": j_ctrl.get_pendapatan_per_hari("Selasa"),
        "rabu": j_ctrl.get_pendapatan_per_hari("Rabu"),
        "kamis": j_ctrl.get_pendapatan_per_hari("Kamis"),
        "jumat": j_ctrl.get_pendapatan_per_hari("Jumat"),
        "total_minggu": j_ctrl.get_total_mingguan()
    }
    return render_template('index.html', page='dashboard', jadwal=data_jadwal, laporan=laporan)

@app.route('/pasien')
def daftar_pasien():
    """Halaman List Pasien"""
    return render_template('index.html', page='pasien', semua_pasien=p_ctrl.daftar_pasien)

@app.route('/jadwal')
def daftar_jadwal():
    """Halaman Khusus Jadwal"""
    data_jadwal = [j.get_detail_jadwal() for j in j_ctrl.daftar_jadwal]
    return render_template('index.html', page='jadwal', jadwal=data_jadwal)

@app.route('/bayar/<int:id_jadwal>')
def proses_bayar(id_jadwal):
    """Proses Logika Bayar"""
    j_ctrl.set_lunas(id_jadwal)
    return redirect(url_for('index'))

@app.route('/pasien_detail/<id_pasien>')
def detail_pasien(id_pasien):
    """Pencarian Pasien berdasarkan ID"""
    pasien = p_ctrl.get_by_id(id_pasien)
    if pasien:
        return f"Nama: {pasien.nama}, Keluhan: {pasien.keluhan}"
    return "Pasien tidak ditemukan", 404

@app.route('/laporan')
def laporan_biaya():
    """Halaman khusus laporan keuangan"""
    laporan = {
        "senin": j_ctrl.get_pendapatan_per_hari("Senin"),
        "selasa": j_ctrl.get_pendapatan_per_hari("Selasa"),
        "rabu": j_ctrl.get_pendapatan_per_hari("Rabu"),
        "kamis": j_ctrl.get_pendapatan_per_hari("Kamis"),
        "jumat": j_ctrl.get_pendapatan_per_hari("Jumat"),
        "total_minggu": j_ctrl.get_total_mingguan()
    }
    return render_template('index.html', page='laporan', laporan=laporan)

@app.route('/hapus_jadwal/<int:id_jadwal>')
def hapus_jadwal(id_jadwal):
    """Fitur Hapus Data Jadwal"""
    j_ctrl.delete(id_jadwal)
    return redirect(url_for('index'))

if __name__ == '__main__':
    print("Server Klinik Santiago aktif di http://127.0.0.1:5000")
    app.run(debug=True)