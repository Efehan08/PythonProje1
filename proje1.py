print("Stüdyo Yönetim Sistemine Hoş Heldiniz!")
isim = input("Stüdyonuza vermek istediğiniz ismi girin: ")
butce = 15000
envanter = ["Siyah Boya", "Suni Deri", "Transfer Kağıdı"]

for i in range(1,6,1):
    print(f"{i}. Gün Başlıyor. Mevcut Bütçeniz: {butce}")
    secim = int(input("1- Envanteri Gör\n2- Yeni Makine/Ekipman Al\n3- Eski Ekipmanı Çöpe At\n4- Günü Dinlenerek Geçir\n5- Dükkanı Kapat"))
    
    match secim:
        case 1:
            for index in range(len(envanter)):
                print(envanter[i])
        case 2:
            alinan = input("Hangi Ekipmanı Almak İstersiniz?")
            ekipmanFiyat = 3000
            if butce >= ekipmanFiyat:
                butce -= ekipmanFiyat
                envanter.append(alinan) 
                print("Ekipman Satın Alındı.")
            else:
                print("Bütçeniz Yetersiz!")
        case 3:
            silinen = input("Atmak İstediğiniz Eşyayı Seçin")
            envanter.remove(silinen)
        case 4:
            continue
        case 5:
            print("Dükkan Kapatılıyor. İyi Günler!")
            break
        case _:
            print("Hatalı Tuşlama Yaptınız!")