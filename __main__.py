#Gerekli Fonksiyonlar Ve Kütüphaneler Dahil Ediliyor.
from Libs import TryParse
from Libs import Debug
import random

#Geliştirme Modunu Aktif/Pasif Etmek İçin Manuel Ayarlanır
DevMode = True

#Kullanıcıya Sayı Türü Seçenekleri
print("1 - Tek Sayı");
print("2 - Çift Sayı ");
print("3 - Programı Kapat")

#Kullanıcı Seçimine Göre İşlem Yapılır
DoS,SuccessState = TryParse(input("Seçiminizi yapınız: "));
if DoS == 1:
    print("Tek Sayı Seçildi");
elif DoS == 2:
    print("Çift Sayı Seçildi");
elif DoS == 3:
    print("Program Kapatılıyor...");
    exit();
else:
    print("Geçersiz Seçim!");
    exit();

#Değişken Dönüştürme İşleminin Sonucu Hata Ayıklama Modunda Gösterilir
Debug(DevMode, "Değişken Çevirme:", "Başarılı" if SuccessState else "Başarısız","\nKarşıt Değer Tipi:", type(DoS));

#Kullanıcıdan İlk Sayı Alınır Ve Sayısal Değere Dönüştürülür
N1,SuccessState = TryParse(input("1.Sayıyı Giriniz:"));
#İlk Sayının Değeri Ve Veri Tipi Kontrol Amacıyla Gösterilir
print(N1);
Debug(DevMode, "Değişken Çevirme:","Başarılı" if SuccessState else "Başarısız", "\nSayı 1 Tipi:", type(N1));

#Kullanıcıdan İkinci Sayı Alınır Ve Sayısal Değere Dönüştürülür
N2,SuccessState = TryParse(input("2.Sayıyı Giriniz:"));
#İKinci Sayının Değeri Ve Veri Tipi Kontrol Amacıyla Gösterilir
print(N2);
Debug(DevMode, "Değişken Çevirme:","Başarılı" if SuccessState else "Başarısız", "\nSayı 2 Tipi:", type(N2));

#Seçilen Sayı Türüne Göre Girilen Sayıların Uygunluğu Kontrol Edilir
if DoS == 1:
    if N1 % 2 != 0 and N2 % 2 != 0:
        print("Girilen Sayılar Tek Sayıdır");
    else:
        exit("Girilen Sayılar Tek Sayı Değildir");
elif DoS == 2:
    if N1 % 2 == 0 and N2 % 2 == 0:
        print("Girilen Sayılar Çift Sayıdır");
    else:
        exit("Girilen Sayılar Çift Sayı Değildir");
else:
    print("Sayı Seçilen Tür ile Uyumlu Değildir");

#Dört İşlem Arasından Rastgele Bir İşlem Seçilir
CalcType = random.choice(["+", "-", "*", "/"]);

#Seçilen İşleme Göre Matematiksel Hesaplama Gerçekleştirilir
match CalcType:
    case "+":
        Result = N1 + N2
    case "-":
        Result = N1 - N2;
    case "*":
        Result = N1 * N2;
    case "/":
        # Sıfıra Bölme Hatasını Önlemek İçin Kontrol Yapılır
        if N2 != 0:
            Result = round(N1 / N2);
        else:
            exit("0 ile Bölme Yapılamaz")

#Gerçekleştirilecek İşlem Kullanıcıya Gösterilir
print("İşleminiz:", N1, CalcType, N2);

# Kullanıcıdan İşlemin Sonucunu Tahmin Etmesi İstenir, 3 Hakkı Vardır
for i in range(3):
    Guess, SuccessState = TryParse(input("Sonucu Tahmin Ediniz/Hesaplayınız:"))

    if Guess == Result:
        print("Tebrikler Doğru Cevap!")
        break
    else:
        print("Yanlış Cevap!")
        print("Kalan Hak:", 2 - i)

# Kullanıcı Tahmini İle Gerçek Sonuç Karşılaştırılır
if Guess == Result:
    print("Tebrikler Doğru Cevap!")
else:
    print("Yanlış Cevap!");
    print("Doğru Sonuç:", Result)