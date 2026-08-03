def fibo(n):
    if n <= 1:
        return n
    else:
        return fibo(n-1) + fibo(n-2)
        

angka = int(input("Masukkan angka: "))
hasil = fibo(angka)
print(hasil)