#Nama  : Syalsabila Ayasa
#NIM   : 4332611055
#Kelas : RKS 1B Malam

 #Soal 1
#satu fungsi baru
import os 
import hashlib
def menu_cek_integritas():
    nama_berkas = input ("Nama berkas: ").strip()
    try:
        with open(nama_berkas, "rb") as f:
            current_hash = hashlib.sha256(f.read()).hexdigest()

        baseline_file = f"baseline-{nama_berkas}"

        if not os.path.exists(baseline_file):
            with open(baseline_file, "w") as f:
                f.write(current_hash)
            print(f"Baseline disimpan ke {baseline_file}")
        else:
            with open(baseline_file, "r") as f:
                baseline_hash = f.read().strip()

            if current_hash== baseline_hash:
                print(f"AMAN: {nama_berkas} tidak berubah.")
            else:
                print(f"PERINGATAN: {nama_berkas} telah berubah!")

    except FileNotFoundError:
        print(f"ERROR: {nama_berkas} tidak ditemukan.")


 #Soal 3
def muat_ports(nama_berkas="ports.txt"):
    ports = []
    try:
        with open(nama_berkas, "r") as f:
            for baris in f:
                baris_str = baris.strip()
                if baris_str.isdigit():
                    ports.append(int(baris_str))
    except FileNotFoundError:
        print(f"{nama_berkas} tidak ada, mulai dengan data kosong.")
    return ports

def menu_cek_port(ports):
    if not ports:
        print("belum ada port untuk di cek.")
        return
    try:
        p = int(input("Port: "))
        if p in ports:
            print(f"Port {p} ditemukan di dafter.")

        else:
            print(f"Ports {p} tidak ada di daftar.")
    except ValueError:
        print("Port harus berupa angka.")

def menu_hash_teks():
    teks = input("Teks: ")
    hasil = hashlib.sha256(teks.encode()).hexdigest()[:16]
    print(f"Hash SHA-256: {hasil}")

def main():
    ports = muat_ports("ports.txt")

    while True:
        print("\n= Toolkit =")
        print("1. Cek port")
        print("2. Hash teks")
        print("3. Cek integritas berkas")
        print("0. Keluar")

        pilih = input("pilih (1/2/3/0): ").strip()
        if pilih == "1":
            menu_cek_port(ports)
        elif pilih == "2":
            menu_hash_teks()
        elif pilih == "3":
            menu_cek_integritas()
        elif pilih == "0":
            print("Sampai jumpa!")
            break
        else:
            print(f"Pilihan {pilih} tidak ditemukan.")

if __name__ == "__main__":
    main()
