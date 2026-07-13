class KlinikView:
    @staticmethod
    def tampilkan_tabel_jadwal(data_jadwal):
        print(f"{'ID':<4} | {'WAKTU':<15} | {'PASIEN':<10} | {'DOKTER':<15} | {'BIAYA':<10}")
        print("-" * 65)
        
        for item in data_jadwal:
            idx = item['id']
            waktu = item['waktu']
            pasien = item['pasien']
            dokter = item['dokter']
            biaya = f"Rp{item['biaya']:,}" 
            
            print(f"{idx:<4} | {waktu:<15} | {pasien:<10} | {dokter:<15} | {biaya:<10}")
        print("-" * 65)