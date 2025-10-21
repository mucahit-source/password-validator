import re, random


def control(password):

    if len(password) <  8:
        raise ValueError("Girdiğiniz şifre en az 8 karakter içermelidir.")

    if not re.search(r"[A-Z]", password):
        raise ValueError("Şifre en az 1 büyük harf içermelidir.")
    
    if not re.search(r"[a-z]", password):
        raise ValueError("Şifre en az 1 küçük harf içermelidir.")
    
    if not re.search(r"[0-9]", password):
        raise ValueError("Şifre en az 1 adet rakam içermelidir.")

    if  re.search(r"\s", password):
        raise ValueError("Şifre boşluk içeremez.")
    
    if not re.search(r"[^a-zA-Z0-9]", password):
        raise ValueError("Şifre en az 1 özel karakter içermelidir.")
    
    return f"Şifreniz Kurallara uygun. {password}"


def produce():
    pattern = re.compile(r'(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*()_+=\-]).{8}$')
    chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+=-'
    while True:
        pw = ''.join(random.choice(chars) for _ in range(8))
        if pattern.match(pw):
            print("Oluşturulan şifre:", pw)
            break


while True:
    try: 
        password = input("Şifrenizi giriniz:")
        print(control(password))
        break
    except Exception as a:
        print(a)
        x = input("Şifre kurala uygun değil dilerseniz otomatik olarak üretilsin (e/h)")
        if x.lower() !="h":
            produce()
            break

