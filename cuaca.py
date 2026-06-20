import requests

def ambil_koordinat(nama_kota):
    """Mencari koordinat (latitude & longitude) berdasarkan nama kota"""
    # Menambahkan filter ", Indonesia" agar pencarian lebih akurat
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={nama_kota}&count=1&language=id&format=json"
    
    try:
        respons = requests.get(url)
        data = respons.json()
        
        if "results" in data and len(data["results"]) > 0:
            hasil = data["results"][0]
            # Memastikan hasil pencarian masih di wilayah Indonesia
            if hasil.get("country") == "Indonesia":
                return {
                    "lat": hasil["latitude"],
                    "lon": hasil["longitude"],
                    "nama": hasil["name"],
                    "provinsi": hasil.get("admin1", "Tidak diketahui")
                }
            else:
                # Jika kota ketemu tapi di luar Indonesia
                return None
        return None
    except Exception as e:
        print(f"Gagal terhubung ke layanan geocoding: {e}")
        return None

def ambil_cuaca(lat, lon):
    """Mengambil data prediksi cuaca berdasarkan koordinat"""
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&timezone=Asia%2FJakarta"
    
    try:
        respons = requests.get(url)
        data = respons.json()
        if "current_weather" in data:
            return data["current_weather"]
        return None
    except Exception as e:
        print(f"Gagal mengambil data cuaca: {e}")
        return None

def interpretasi_kode_cuaca(kode):
    """Mengubah kode cuaca WMO menjadi teks yang mudah dipahami"""
    skema_cuaca = {
        0: "Cerah",
        1: "Cerah Berawan", 2: "Berawan", 3: "Mendung",
        45: "Kabut", 48: "Kabut Rime",
        51: "Gerimis Ringan", 53: "Gerimis Sedang", 55: "Gerimis Padat",
        61: "Hujan Ringan", 63: "Hujan Sedang", 65: "Hujan Lebat",
        71: "Hujan Salju Ringan", 73: "Hujan Salju Sedang", 75: "Hujan Salju Lebat",
        80: "Hujan Pancaroba Ringan", 81: "Hujan Pancaroba Sedang", 82: "Hujan Pancaroba Ganas",
        95: "Badai Petir", 96: "Badai Petir dengan Hujan Es Ringan", 99: "Badai Petir dengan Hujan Es Lebat"
    }
    return skema_cuaca.get(kode, "Kondisi Tidak Diketahui")

def main():
    print("=" * 45)
    print("  APLIKASI PREDIKSI CUACA KOTA DI INDONESIA  ")
    print("=" * 45)
    
    while True:
        kota_input = input("\nMasukkan nama kota (atau ketik 'keluar' untuk berhenti): ").strip()
        
        if kota_input.lower() == 'keluar':
            print("Terima kasih telah menggunakan aplikasi ini!")
            break
            
        if not kota_input:
            print("Nama kota tidak boleh kosong.")
            continue
            
        print(f"Mencari data untuk kota '{kota_input}'...")
        info_kota = ambil_koordinat(kota_input)
        
        if info_kota:
            print(f"\n[Kota Ditemukan]: {info_kota['nama']}, Provinsi {info_kota['provinsi']}")
            print("Mengambil data cuaca terbaru...")
            
            data_cuaca = ambil_cuaca(info_kota['lat'], info_kota['lon'])
            
            if data_cuaca:
                suhu = data_cuaca['temperature']
                kecepatan_angin = data_cuaca['windspeed']
                status_cuaca = interpretasi_kode_cuaca(data_cuaca['weathercode'])
                waktu = data_cuaca['time'].replace("T", " ")
                
                print("-" * 40)
                print(f" Waktu Pantau     : {waktu}")
                print(f" Kondisi Cuaca    : {status_cuaca}")
                print(f" Suhu             : {suhu}°C")
                print(f" Kecepatan Angin  : {kecepatan_angin} km/jam")
                print("-" * 40)
            else:
                print("Gagal mendapatkan detail cuaca untuk kota tersebut.")
        else:
            print("Kota tidak ditemukan atau tidak berada di wilayah Indonesia.")

if __name__ == "__main__":
    main()