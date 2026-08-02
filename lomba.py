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
        query = "SELECT * FROM lomba"
        cursor.execute(query)
        results = cursor.fetchall()
        
        print("======================================================================================")
        print("                                      DATA LOMBA                                      ")
        print("======================================================================================")
        print(f"{'ID':<6} | {'Nama Lomba':<30} | {'Kategori':<15} | {'Biaya':<18} | {'Kuota':<5}")
        print("-" * 86)
        for row in results:
            print(f"{row[0]:<6} | {row[1]:<30} | {row[2]:<15} | Rp. {row[3]:<14,.0f} | {row[4]:<5}")
        print("======================================================================================")
        cursor.close()
        conn.close()

def tambah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Tambah Data lomba ---")
        id_lomba = input("ID Lomba (contoh: L001): ")
        nama_lomba = input("Nama Lomba: ")
        kategori_lomba = input("Kategori: ")
        biaya = int(input("Biaya Pendaftaran: "))
        kuota = int(input("Kuota Maksimal: "))
        
        query = "INSERT INTO lomba (id_lomba, nama_lomba, kategori_lomba, biaya_pendaftaran, kuota) VALUES (%s, %s, %s, %s, %s)"
        values = (id_lomba, nama_lomba, kategori_lomba, biaya, kuota)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data perlombaan berhasil ditambahkan!")
        except Error as e:
            print(f"Gagal menambahkan data: {e}")
        finally:
            cursor.close()
            conn.close()

def ubah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Ubah Data lomba ---")
        id_lomba = input("Masukkan ID Lomba yang ingin diubah: ")
        
        cursor.execute("SELECT * FROM lomba WHERE id_lomba = %s", (id_lomba,))
        if not cursor.fetchone():
            print("Data tidak ditemukan.")
            return

        nama_lomba = input("Nama Lomba Baru: ")
        kategori_lomba = input("Kategori Baru: ")
        biaya = int(input("Biaya Pendaftaran Baru: "))
        kuota = int(input("Kuota Maksimal Baru: "))
        
        query = """UPDATE lomba SET nama_lomba = %s, kategori_lomba = %s, biaya_pendaftaran = %s, kuota = %s WHERE id_lomba = %s"""
        values = (nama_lomba, kategori_lomba, biaya, kuota, id_lomba)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data lomba berhasil diperbarui!")
        except Error as e:
            print(f"Gagal mengubah data: {e}")
        finally:
            cursor.close()
            conn.close()

def hapus_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Hapus Data lomba---")
        id_lomba = input("Masukkan ID Lomba yang ingin dihapus: ")
        
        query = "DELETE FROM lomba WHERE id_lomba = %s"
        try:
            cursor.execute(query, (id_lomba,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data lomba berhasil dihapus!")
            else:
                print("ID Lomba tidak ditemukan.")
        except Error as e:
            print(f"Gagal menghapus data: {e}")
        finally:
            cursor.close()
            conn.close()

def main():
    while True:
        print("+--------------------------------------+")
        print("|        SISTEM MANAJEMEN LOMBA        |")
        print("+--------------------------------------+")
        print("| 1. Tampilkan Data lomba              |")
        print("| 2. Tambah Data lomba                 |")
        print("| 3. Ubah Data lomba                   |")
        print("| 4. Hapus Data lomba                  |")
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