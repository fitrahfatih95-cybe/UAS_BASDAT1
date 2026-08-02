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
        query = "SELECT * FROM juri"
        cursor.execute(query)
        results = cursor.fetchall()
        
        print("\n=====================================================================================")
        print("                                     DATA JURI                                       ")
        print("=====================================================================================")
        print(f"{'ID':<6} | {'ID Lomba':<10} | {'Nama Juri':<25} | {'Username':<15} | {'Spesialis':<20}")
        print("-" * 88)
        for row in results: 
            print(f"{row[0]:<6} | {row[1]:<10} | {row[2]:<25} | {row[3]:<15} | {row[5]:<20}")
        print("=====================================================================================")
        cursor.close()
        conn.close()

def tambah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Tambah Data Juri ---")
        id_juri = input("ID Juri: ")
        id_lomba = input("ID Lomba: ")
        nama = input("Nama Juri: ")
        username = input("Username: ")
        password = input("Password: ")
        spesialis = input("Spesialis: ")
        
        query = "INSERT INTO juri (id_juri, id_lomba, nama_juri, username, password, spesialis) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (id_juri, id_lomba, nama, username, password, spesialis)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data juri berhasil ditambahkan!")
        except Error as e:
            print(f"Gagal menambahkan data: {e}")
        finally:
            cursor.close()
            conn.close()

def ubah_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Ubah Data Juri ---")
        id_juri = input("Masukkan ID Juri yang ingin diubah: ")
        
        cursor.execute("SELECT * FROM juri WHERE id_juri = %s", (id_juri,))
        if not cursor.fetchone():
            print("Data tidak ditemukan.")
            return

        id_lomba = input("ID Lomba Baru: ")
        nama = input("Nama Juri Baru: ")
        username = input("Username Baru: ")
        password = input("Password Baru: ")
        spesialis = input("Spesialis Baru: ")
        
        query = """UPDATE juri SET id_lomba = %s, nama_juri = %s, username = %s, password = %s, spesialis = %s WHERE id_juri = %s"""
        values = (id_lomba, nama, username, password, spesialis, id_juri)
        
        try:
            cursor.execute(query, values)
            conn.commit()
            print("Data juri berhasil diperbarui!")
        except Error as e:
            print(f"Gagal mengubah data: {e}")
        finally:
            cursor.close()
            conn.close()

def hapus_data():
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        print("--- Hapus Data Juri ---")
        id_juri = input("Masukkan ID Juri yang ingin dihapus: ")
        
        query = "DELETE FROM juri WHERE id_juri = %s"
        try:
            cursor.execute(query, (id_juri,))
            conn.commit()
            if cursor.rowcount > 0:
                print("Data juri berhasil dihapus!")
            else:
                print("ID Juri tidak ditemukan.")
        except Error as e:
            print(f"Gagal menghapus data: {e}")
        finally:
            cursor.close()
            conn.close()

def main():
    while True:
        print("+--------------------------------------+")
        print("|         SISTEM MANAJEMEN JURI        |")
        print("+--------------------------------------+")
        print("| 1. Tampilkan Data Juri               |")
        print("| 2. Tambah Data Juri                  |")
        print("| 3. Ubah Data Juri                    |")
        print("| 4. Hapus Data Juri                   |")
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