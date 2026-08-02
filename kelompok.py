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
        query = "SELECT * FROM kelompok"
        cursor.execute(query)
        results = cursor.fetchall()
        
        print("\n=============================================================================")
        print("                               DATA KELOMPOK                                 ")
        print("=============================================================================")
        print(f"{'ID':<6} | {'ID Lomba':<10} | {'Nama Kelompok':<30} | {'Tanggal Pendaftaran':<20}")
        print("-" * 75)
        for row in results: 
            print(f"{row[0]:<6} | {row[1]:<10} | {row[2]:<30} | {str(row[3]):<20}")
        print("=============================================================================")
        cursor.close()
        conn.close()

def tambah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Tambah Data Kelompok ---")
        id_kelompok = input("ID Kelompok (contoh: K001): ")
        id_lomba = input("ID Lomba: ")
        nama_kelompok = input("Nama Kelompok: ")
        tanggal = input("Tanggal Pendaftaran (YYYY-MM-DD): ")
        
        # Udah diganti jadi nama_kelompok sesuai describe MySQL lu!
        query = "INSERT INTO kelompok (id_kelompok, id_lomba, nama_kelompok, tanggal_terbentuk) VALUES (%s, %s, %s, %s)"
        values = (id_kelompok, id_lomba, nama_kelompok, tanggal)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data kelompok berhasil ditambahkan!")
        except Error as e:
            print(f"Gagal menambahkan data: {e}")
        finally:
            cursor.close()
            conn.close()

def ubah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Ubah Data Kelompok ---")
        id_kelompok = input("Masukkan ID Kelompok yang ingin diubah: ")
        
        cursor.execute("SELECT * FROM kelompok WHERE id_kelompok = %s", (id_kelompok,))
        if not cursor.fetchone():
            print("Data tidak ditemukan.")
            return

        id_lomba = input("ID Lomba Baru: ")
        nama_kelompok = input("Nama Kelompok Baru: ")
        tanggal = input("Tanggal Pendaftaran Baru (YYYY-MM-DD): ")
        
        # Udah diganti jadi nama_kelompok sesuai describe MySQL lu!
        query = """UPDATE kelompok SET id_lomba = %s, nama_kelompok = %s, tanggal_terbentuk = %s WHERE id_kelompok = %s"""
        values = (id_lomba, nama_kelompok, tanggal, id_kelompok)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data kelompok berhasil diperbarui!")
        except Error as e:
            print(f"Gagal mengubah data: {e}")
        finally:
            cursor.close()
            conn.close()

def hapus_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Hapus Data Kelompok ---")
        id_kelompok = input("Masukkan ID Kelompok yang ingin dihapus: ")
        
        query = "DELETE FROM kelompok WHERE id_kelompok = %s"
        try:
            cursor.execute(query, (id_kelompok,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data kelompok berhasil dihapus!")
            else:
                print("ID Kelompok tidak ditemukan.")
        except Error as e:
            print(f"Gagal menghapus data: {e}")
        finally:
            cursor.close()
            conn.close()

def main():
    while True:
        print("\n+--------------------------------------+")
        print("|      SISTEM MANAJEMEN KELOMPOK       |")
        print("+--------------------------------------+")
        print("| 1. Tampilkan Data Kelompok           |")
        print("| 2. Tambah Data Kelompok              |")
        print("| 3. Ubah Data Kelompok                |")
        print("| 4. Hapus Data Kelompok               |")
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