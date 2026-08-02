import mysql.connector
from mysql.connector import Error

def connect_db():
    try:
        connection = mysql.connector.connect(
            host='localhost', database='db_manajemen_lomba', user='root', password='fathra272815'        
        )
        return connection
    except Error as e:
        print(f"Koneksi ke database gagal: {e}")
        return None

def tampil_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        query = "SELECT * FROM hadiah"
        cursor.execute(query)
        results = cursor.fetchall()
        
        print("\n======================================================================================")
        print("                                    DATA HADIAH                                       ")
        print("======================================================================================")
        print(f"{'ID':<6} | {'ID Lomba':<10} | {'Kelompok':<10} | {'Kategori':<15} | {'Nominal':<18} | {'Sertifikat':<15}")
        print("=" * 89)
        for row in results: 
            print(f"{row[0]:<6} | {row[1]:<10} | {row[2]:<10} | {row[3]:<15} | Rp. {row[4]:<14,.0f} | {row[5]:<15}")
        print("======================================================================================")
        cursor.close()
        conn.close()

def tambah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Tambah Data Hadiah ---")
        id_hadiah = input("ID Hadiah: ")
        id_lomba = input("ID Lomba: ")
        id_kelompok = input("ID Kelompok: ")
        kategori = input("Kategori Juara: ")
        nominal = int(input("Nominal Uang: "))
        sertifikat = input("Sertifikat: ")
        
        query = "INSERT INTO hadiah (id_hadiah, id_lomba, id_kelompok, kategori_juara, nominal_uang, sertifikat) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (id_hadiah, id_lomba, id_kelompok, kategori, nominal, sertifikat)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data hadiah berhasil ditambahkan!")
        except Error as e:
            print(f"Gagal menambahkan data: {e}")
        finally:
            cursor.close()
            conn.close()

def ubah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Ubah Data Hadiah ---")
        id_hadiah = input("Masukkan ID Hadiah yang ingin diubah: ")
        
        cursor.execute("SELECT * FROM hadiah WHERE id_hadiah = %s", (id_hadiah,))
        if not cursor.fetchone():
            print("Data tidak ditemukan.")
            return

        id_lomba = input("ID Lomba Baru: ")
        id_kelompok = input("ID Kelompok Baru: ")
        kategori_juara = input("Juara: ")
        nominal = int(input("Nominal Uang Baru: "))
        sertifikat = input("Sertifikat Baru: ")
        
        query = """UPDATE hadiah SET id_lomba = %s, id_kelompok = %s, kategori_juara = %s, nominal_uang = %s, sertifikat = %s WHERE id_hadiah = %s"""
        values = (id_lomba, id_kelompok, kategori_juara, nominal, sertifikat, id_hadiah)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data hadiah berhasil diperbarui!")
        except Error as e:
            print(f"Gagal mengubah data: {e}")
        finally:
            cursor.close()
            conn.close()

def hapus_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Hapus Data Hadiah ---")
        id_hapus = input("Masukkan ID Hadiah yang ingin dihapus: ")
        
        query = "DELETE FROM hadiah WHERE id_hadiah = %s"
        try:
            cursor.execute(query, (id_hapus,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data hadiah berhasil dihapus!")
            else:
                print("ID Hadiah tidak ditemukan.")
        except Error as e:
            print(f"Gagal menghapus data: {e}")
        finally:
            cursor.close()
            conn.close()

def main():
    while True:
        print("\n+--------------------------------------+")
        print("|        SISTEM MANAJEMEN HADIAH       |")
        print("+--------------------------------------+")
        print("| 1. Tampilkan Data Hadiah             |")
        print("| 2. Tambah Data Hadiah                |")
        print("| 3. Ubah Data Hadiah                  |")
        print("| 4. Hapus Data Hadiah                 |")
        print("| 5. Keluar                            |")
        print("+--------------------------------------+")
        pilihan = input("Pilih Menu (1-5): ")
        
        if pilihan == '1': tampil_data()
        elif pilihan == '2': tambah_data()
        elif pilihan == '3': ubah_data()
        elif pilihan == '4': hapus_data()
        elif pilihan == '5': 
            print("Program selesai.")
            break
        else: print("Pilihan salah. Coba lagi.")

if __name__ == "__main__":
    main()