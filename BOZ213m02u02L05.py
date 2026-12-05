date = input("Doğum tarihinizi girin (şu formatta: YYYYMMDD veya YYYYDDMM, 8 basamaklı): ")

if len(date) != 8 or not date.isdigit():
    print("Geçersiz tarih formatı.")
else:
    while len(date) > 1:
        total = 0
        for digit in date:
            total += int(digit)
        date = str(total)
    print(" Yaşam Rakamınız: " + date)
