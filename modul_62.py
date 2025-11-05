def get_ordinal_suffix(nomor):
    
    # Aturan khusus untuk 11, 12, dan 13: semuanya menggunakan 'th'
    if 11 <= nomor % 100 <= 13:
        return 'th'
    
    # Aturan umum berdasarkan digit terakhir
    digit_terakhir = nomor % 10
    
    if digit_terakhir == 1:
        return 'st'
    elif digit_terakhir == 2:
        return 'nd'
    elif digit_terakhir == 3:
        return 'rd'
    else:
        return 'th'

def ordinal_number_program():
    
    print("Ordinal Number")
    print("ketik 0 untuk menghentikan program")
    
    while True:
        try:
            # Mengambil input dari pengguna
            angka = int(input("masukkan angka: "))
            
            # Keluar dari loop jika input adalah 0
            if angka == 0:
                # Untuk 0, sesuai dengan gambar, akhiran yang diberikan adalah 'th'
                print(f"(0, 'th')") 
                break

            # Pastikan bilangan positif untuk ordinal
            if angka < 0:
                print("Masukkan bilangan positif.")
                continue

            # Memanggil fungsi get_ordinal_suffix dengan parameter 'angka'
            suffix = get_ordinal_suffix(angka)
            
            # Menampilkan output sesuai format (angka, 'suffix')
            print(f"({angka}, '{suffix}')")

        except ValueError:
            print("Input tidak valid. Harap masukkan bilangan bulat.")
            continue
            
    print("terima kasih telah menggunakan program saya")

ordinal_number_program()