total = 0
quantity_angka = 0

while True:
    inputan = input("Masukkan angka(ketik 'selesai' jika sudah): ")
    if inputan == "selesai":
        break

    angka = int(inputan)
    total += angka
    quantity_angka += 1
rata_rata = total/quantity_angka
print(rata_rata)
    
    