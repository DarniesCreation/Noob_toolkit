import string
import secrets
import getpass

password = getpass.getpass("Enter your password: ")


def analyze_of_password(password):
    number_of_special = 0
    number_of_lower = 0
    number_of_upper = 0
    number_of_digits = 0
    special_chars= string.punctuation

    for i in password:
        if i in special_chars:
            number_of_special += 1
        if i.islower():
            number_of_lower += 1
        if i.isupper():
            number_of_upper += 1
        if i.isdigit():
            number_of_digits += 1

    password_data = {
        "length": len(password),
        "upper_chars" : number_of_upper,
        "lower_chars" : number_of_lower,
        "digits" : number_of_digits,
        "special_chars" : number_of_special
    }

    return password_data

analyze_data = analyze_of_password(password)

def help_with_password(analyze_data):
    if analyze_data["digits"] == 0 or analyze_data["digits"] == 1:
        print("Пароль должен содержать 2 или более цифры")
    if analyze_data["lower_chars"] == 0:
        print("Пароль должен содержать буквы нижнего регистра")
    if analyze_data["upper_chars"] == 0:
        print("Пароль должен содержать буквы верхнего регистра")
    if analyze_data["special_chars"] == 0:
        print("Пароль должен содержать спец символы")
    if analyze_data["length"] < 8:
        print("Пароль должен быть минимум 8 символов")


def password_strength(analyze_data):
    strength = 0

    if analyze_data["length"]  >= 8:
        strength += 1
    if analyze_data["length"]  >= 12:
        strength += 1
    if analyze_data["length"] >= 16:
        strength += 1
    if analyze_data["special_chars"] >= 1:
        strength += 1
    if analyze_data["lower_chars"] >= 1:
        strength += 1
    if analyze_data["upper_chars"] >= 1:
        strength += 1
    if analyze_data["digits"] >= 3:
        strength += 1

    return strength

strength = password_strength(analyze_data)

def strength_tier(strength):
    if strength <= 2:
        print('\n!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!\nVery weak')
    if strength > 2 and strength <= 4:
        print('\n!!!!!!!!!!!!!!!!!\nWeak')    
    if strength > 4 and strength <= 6:
        print('\n!!!!!!!!!\nMedium')    
    if strength > 6:
        print('\nСойдет') 

def password_generator():
    password_list = []

    password_list += [secrets.choice(string.digits) for i in range(4)]
    password_list += [secrets.choice(string.punctuation) for i in range(3)]
    password_list += [secrets.choice(string.ascii_uppercase) for i in range(5)]
    password_list += [secrets.choice(string.ascii_lowercase) for i in range(5)]

    secrets.SystemRandom().shuffle(password_list)

    return  "".join(password_list)

generated_password = password_generator()

print("\n============================\nAnalyze of your password\n============================")
print("Длина пароля: ", analyze_data["length"])
print("Количество букв верхнего регистра: ", analyze_data["upper_chars"])
print("Количество букв нижнего регистра: ", analyze_data["lower_chars"])
print("Количество цифр: ", analyze_data["digits"])
print("Количество спецсимволов: ", analyze_data["special_chars"], "\n")

help_with_password(analyze_data)
password_strength(analyze_data)
strength_tier(strength)

if strength <= 6:
    print("\nRecomended, generated password: ", generated_password)
