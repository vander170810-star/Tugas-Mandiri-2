def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n*factorial(n-1)

Gokil = int(input("Masukkan angka: "))
print(factorial(Gokil))