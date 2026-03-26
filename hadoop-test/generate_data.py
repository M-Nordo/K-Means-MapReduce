import random

# 200 tane rastgele Müşteri (Gelir, Harcama Skoru) oluştur
with open('data.csv', 'w') as f:
    for _ in range(200):
        gelir = random.randint(15, 120)
        skor = random.randint(1, 100)
        f.write(f"{gelir},{skor}\n")

# Başlangıç için rastgele 3 merkez seç (K=3)
with open('centroids.txt', 'w') as f:
    f.write("20,20\n")
    f.write("60,60\n")
    f.write("100,80\n")

print("Dosyalar oluşturuldu!")