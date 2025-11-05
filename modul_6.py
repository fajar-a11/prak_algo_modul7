def is_prime(n):

    # 1 atau bilangan kurang dari itu bukanlah bilangan prima
    if n <= 1:
        return False
    
    # 2 adalah bilangan prima
    if n == 2:
        return True
    
    # Bilangan genap selain 2 bukanlah bilangan prima
    if n % 2 == 0:
        return False
    
    # Cek pembagi ganjil dari 3 hingga akar kuadrat dari n
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2  # Lompat 2 untuk hanya mengecek bilangan ganjil
        
    return True

def cek_prima():
    # Mengambil input dari pengguna
    try:
        angka = int(input("Masukkan angka: "))
    except ValueError:
        print("Input tidak valid. Harap masukkan bilangan bulat.")
        return

    # Memanggil fungsi is_prime dengan parameter 'angka'
    is_prime_result = is_prime(angka)
    
    if is_prime_result:
        print(f"{angka} adalah bilangan Prima")
    else:
        print(f"{angka} bukanlah bilangan Prima")

cek_prima()