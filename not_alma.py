# not_alma.py
notlar = []

while True:
    giris = input("Not girin (bitirmek icin -1): ")
    if giris == "-1":
        break
    notlar.append(int(giris))

print("Girilen notlar:", notlar)
