# password-validator
Şifreleri kurallara göre doğrulayan ve isteğe göre otomatik şifre üreten Python aracı
# Password Validator & Generator

Python ile yazılmış, şifreleri kurallara göre doğrulayan ve otomatik şifre üreten bir araç.

## Özellikler

- Kullanıcının girdiği şifreyi kontrol eder:
  - En az 8 karakter
  - En az 1 büyük harf
  - En az 1 küçük harf
  - En az 1 rakam
  - En az 1 özel karakter
  - Boşluk içermez
- Hatalı şifre girildiğinde kullanıcıya uyarı verir.
- Kullanıcı isterse otomatik olarak kurallara uygun bir şifre oluşturur.

## Kurulum

1. Depoyu klonlayın:
'''bash'''
git clone  https://github.com/mucahit-source/password-validator.git

2. Python 3 yüklü olduğundan emin olun.

## Kullanım
python password_validator.py

- Program şifre girmenizi isteyecek.
- Eğer şifre kurallara uygun değilse, hataları gösterecek ve otomatik şifre üretmek isteyip istemediğinizi soracak.
- İster otomatik şifre üretin, ister tekrar şifre girin.

## Örnek Çıktı
Şifrenizi giriniz: abc123
Hata: Şifre en az 1 büyük harf içermelidir.
Otomatik şifre oluşturulsun mu? (e/h): e
Otomatik oluşturulan şifre: Ab3@kLm9
