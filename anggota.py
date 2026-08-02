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
        query = "SELECT * FROM anggota"
        cursor.execute(query)
        results = cursor.fetchall()
        
        print("=====================================================================================================")
        print("                                            DATA ANGGOTA                                             ")
        print("=====================================================================================================")
        print(f"{'ID':<6} | {'Kelompok':<10} | {'Nama Anggota':<25} | {'Email':<25} | {'No HP':<15} | {'L/P':<5}")
        print("-" * 101)
        for row in results: 
            print(f"{row[0]:<6} | {row[1]:<10} | {row[2]:<25} | {row[3]:<25} | {row[4]:<15} | {row[5]:<5}")
        print("=====================================================================================================")
        cursor.close()
        conn.close()

def tambah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Tambah Data Anggota ---")
        id_anggota = input("ID Anggota: ")
        id_kelompok = input("ID Kelompok: ")
        nama = input("Nama Anggota: ")
        email = input("Email: ")
        nohp = input("No HP: ")
        jk = input("Jenis Kelamin (L/P): ")
        
        query = "INSERT INTO anggota (id_anggota, id_kelompok, nama_anggota, email, no_hp, jenis_kelamin) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (id_anggota, id_kelompok, nama, email, nohp, jk)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data anggota berhasil ditambahkan!")
        except Error as e:
            print(f"Gagal menambahkan data: {e}")
        finally:
            cursor.close()
            conn.close()

def ubah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Ubah Data Anggota ---")
        id_anggota = input("Masukkan ID Anggota yang ingin diubah: ")
        
        cursor.execute("SELECT * FROM anggota WHERE id_anggota = %s", (id_anggota,))
        if not cursor.fetchone():
            print("Data tidak ditemukan.")
            return

        id_kelompok = input("ID Kelompok Baru: ")
        nama = input("Nama Anggota Baru: ")
        email = input("Email Baru: ")
        nohp = input("No HP Baru: ")
        jk = input("Jenis Kelamin Baru (L/P): ")
        
        query = """UPDATE anggota SET id_kelompok = %s, nama_anggota = %s, email = %s, no_hp = %s, jenis_kelamin = %s WHERE id_anggota = %s"""
        values = (id_kelompok, nama, email, nohp, jk, id_anggota)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data anggota berhasil diperbarui!")
        except Error as e:
            print(f"Gagal mengubah data: {e}")
        finally:
            cursor.close()
            conn.close()

def hapus_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("\n--- Hapus Data Anggota ---")
        id_anggota = input("Masukkan ID Anggota yang ingin dihapus: ")
        
        query = "DELETE FROM anggota WHERE id_anggota = %s"
        try:
            cursor.execute(query, (id_anggota,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data anggota berhasil dihapus!")
            else:
                print("ID Anggota tidak ditemukan.")
        except Error as e:
            print(f"Gagal menghapus data: {e}")
        finally:
            cursor.close()
            conn.close()

def main():
    while True:
        print("\n+--------------------------------------+")
        print("|       SISTEM MANAJEMEN ANGGOTA       |")
        print("+--------------------------------------+")
        print("| 1. Tampilkan Data Anggota            |")
        print("| 2. Tambah Data Anggota               |")
        print("| 3. Ubah Data Anggota                 |")
        print("| 4. Hapus Data Anggota                |")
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