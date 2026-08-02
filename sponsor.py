import mysql.connector
from mysql.connector import Error

def connect_db():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='db_manajemen_lomba',
            user='root',       
            password='fathra272815'        
        )
        return connection
    except Error as e:
        print(f"Koneksi ke database gagal: {e}")
        return None

def tampil_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        query = "SELECT * FROM sponsor"
        cursor.execute(query)
        results = cursor.fetchall()
        
        print("===============================================================================")
        print("                                 DATA SPONSOR                                  ")
        print("===============================================================================")
        print(f"{'ID':<6} | {'ID Lomba':<10} | {'Perusahaan':<25} | {'Paket':<10} | {'Dana':<18}")
        print("-" * 79)
        for row in results: 
            print(f"{row[0]:<6} | {row[1]:<10} | {row[2]:<25} | {row[3]:<10} | Rp. {row[4]:<14,.0f}")
        print("===============================================================================")
        cursor.close()
        conn.close()

def tambah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Tambah Data Sponsor ---")
        id_sponsor = input("ID Sponsor: ")
        id_lomba = input("ID Lomba: ")
        perusahaan = input("Nama Perusahaan: ")
        paket = input("Jenis Paket: ")
        nominal = int(input("Nominal Dana: "))
        
        query = "INSERT INTO sponsor (id_sponsor, id_lomba, nama_perusahaan, jenis_paket, nominal_dana) VALUES (%s, %s, %s, %s, %s)"
        values = (id_sponsor, id_lomba, perusahaan, paket, nominal)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data sponsor berhasil ditambahkan!")
        except Error as e:
            print(f"Gagal menambahkan data: {e}")
        finally:
            cursor.close()
            conn.close()

def ubah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Ubah Data Sponsor ---")
        id_sponsor = input("Masukkan ID Sponsor yang ingin diubah: ")
        
        cursor.execute("SELECT * FROM sponsor WHERE id_sponsor = %s", (id_sponsor,))
        if not cursor.fetchone():
            print("Data tidak ditemukan.")
            return

        id_lomba = input("ID Lomba Baru: ")
        perusahaan = input("Nama Perusahaan Baru: ")
        paket = input("Jenis Paket Baru: ")
        nominal = int(input("Nominal Dana Baru: "))
        
        query = """UPDATE sponsor SET id_lomba = %s, nama_perusahaan = %s, jenis_paket = %s, nominal_dana = %s WHERE id_sponsor = %s"""
        values = (id_lomba, perusahaan, paket, nominal, id_sponsor)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data sponsor berhasil diperbarui!")
        except Error as e:
            print(f"Gagal mengubah data: {e}")
        finally:
            cursor.close()
            conn.close()

def hapus_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Hapus Data Sponsor ---")
        id_sponsor = input("Masukkan ID Sponsor yang ingin dihapus: ")
        
        query = "DELETE FROM sponsor WHERE id_sponsor = %s"
        try:
            cursor.execute(query, (id_sponsor,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data sponsor berhasil dihapus!")
            else:
                print("ID Sponsor tidak ditemukan.")
        except Error as e:
            print(f"Gagal menghapus data: {e}")
        finally:
            cursor.close()
            conn.close()

def main():
    while True:
        print("+--------------------------------------+")
        print("|       SISTEM MANAJEMEN SPONSOR       |")
        print("+--------------------------------------+")
        print("| 1. Tampilkan Data Sponsor            |")
        print("| 2. Tambah Data Sponsor               |")
        print("| 3. Ubah Data Sponsor                 |")
        print("| 4. Hapus Data Sponsor                |")
        print("| 5. Keluar                            |")
        print("+--------------------------------------+")
        pilihan = input("Pilih Menu (1-5): ")
        
        if pilihan == '1':
            tampil_data()
        elif pilihan == '2':
            tambah_data()
        elif pilihan == '3':
            ubah_data()
        elif pilihan == '4':
            hapus_data()
        elif pilihan == '5':
            print("Program selesai.")
            break
        else:
            print("Pilihan salah. Coba lagi.")

if __name__ == "__main__":
    main()