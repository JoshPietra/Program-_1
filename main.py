import math

def kalkulator_scientific():
    print("Kalkulator Scientific")
    print("Operasi yang tersedia:")
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Pangkat (^)")
    print("6. Akar Kuadrat (sqrt)")
    print("7. Sinus (sin)")
    print("8. Kosinus (cos)")
    print("9. Tangen (tan)")
    print("10. Logaritma (log)")
    print("11. Logaritma Natural (ln)")
    print("12. Eksponensial (exp)")
    print("13. Konstanta Pi")
    print("14. Konstanta e")
    print("15. Keluar")

    while True:
        try:
            pilihan = input("Pilih operasi (1-15): ")
            if pilihan == '15':
                print("Terima kasih telah menggunakan kalkulator!")
                break
            elif pilihan in ['1', '2', '3', '4', '5']:
                a = float(input("Masukkan angka pertama: "))
                b = float(input("Masukkan angka kedua: "))
                if pilihan == '1':
                    hasil = a + b
                    print(f"Hasil: {a} + {b} = {hasil}")
                elif pilihan == '2':
                    hasil = a - b
                    print(f"Hasil: {a} - {b} = {hasil}")
                elif pilihan == '3':
                    hasil = a * b
                    print(f"Hasil: {a} * {b} = {hasil}")
                elif pilihan == '4':
                    if b == 0:
                        print("Error: Pembagian dengan nol!")
                        continue
                    hasil = a / b
                    print(f"Hasil: {a} / {b} = {hasil}")
                elif pilihan == '5':
                    hasil = a ** b
                    print(f"Hasil: {a} ^ {b} = {hasil}")
            elif pilihan == '6':
                a = float(input("Masukkan angka: "))
                if a < 0:
                    print("Error: Akar kuadrat dari angka negatif!")
                    continue
                hasil = math.sqrt(a)
                print(f"Hasil: sqrt({a}) = {hasil}")
            elif pilihan in ['7', '8', '9']:
                a = float(input("Masukkan sudut dalam derajat: "))
                radian = math.radians(a)
                if pilihan == '7':
                    hasil = math.sin(radian)
                    print(f"Hasil: sin({a}°) = {hasil}")
                elif pilihan == '8':
                    hasil = math.cos(radian)
                    print(f"Hasil: cos({a}°) = {hasil}")
                elif pilihan == '9':
                    hasil = math.tan(radian)
                    print(f"Hasil: tan({a}°) = {hasil}")
            elif pilihan == '10':
                a = float(input("Masukkan angka: "))
                if a <= 0:
                    print("Error: Logaritma dari angka non-positif!")
                    continue
                base = float(input("Masukkan basis (default 10): ") or 10)
                hasil = math.log(a, base)
                print(f"Hasil: log_{base}({a}) = {hasil}")
            elif pilihan == '11':
                a = float(input("Masukkan angka: "))
                if a <= 0:
                    print("Error: Logaritma natural dari angka non-positif!")
                    continue
                hasil = math.log(a)
                print(f"Hasil: ln({a}) = {hasil}")
            elif pilihan == '12':
                a = float(input("Masukkan angka: "))
                hasil = math.exp(a)
                print(f"Hasil: exp({a}) = {hasil}")
            elif pilihan == '13':
                print(f"Konstanta Pi: {math.pi}")
            elif pilihan == '14':
                print(f"Konstanta e: {math.e}")
            else:
                print("Pilihan tidak valid. Silakan coba lagi.")
        except ValueError:
            print("Error: Masukkan angka yang valid.")
        print()

if __name__ == "__main__":
    kalkulator_scientific()