password = input("Enter your password: ")


def analyze_of_password(password):
    number_of_special = 0
    number_of_lower = 0
    number_of_upper = 0
    number_of_digits = 0
    special_chars= "@#$%&!()_-=+{}[]|/><.,`~"

    for i in password:
        if i in special_chars:
            number_of_special += 1
        if i.islower():
            number_of_lower += 1
        if i.isupper():
            number_of_upper += 1
        if i.isdigit():
            number_of_digits += 1

    return number_of_special, number_of_upper, number_of_lower, number_of_digits, len(password)

a = analyze_of_password(password)

password_data = {
    "lenght": a[4],
    "upper_chars" : a[1],
    "lower_chars" : a[2],
    "digits" : a[3],
    "special_chars" : a[0]
}


def help_with_password(lenght, number_of_digits, number_of_lower, number_of_upper, number_of_special):
    if number_of_digits == 0 or number_of_digits == 1:
        print("Пароль должен содержать 2 или более цифры")
    if number_of_lower == 0:
        print("Пароль должен содержать буквы нижнего регистра")
    if number_of_upper == 0:
        print("Пароль должен содержать буквы верхнего регистра")
    if number_of_special == 0:
        print("Пароль должен содержать спец символы")
    if lenght < 8:
        print("Пароль должен быть минимум 8 символов")




print("\n============================\nAnalyze of your password\n============================")
print("Длина пароля: ", password_data["lenght"])
print("Количество букв верхнего регистра: ", password_data["upper_chars"])
print("Количество букв нижнего регистра: ", password_data["lower_chars"])
print("Количество цифр: ", password_data["digits"])
print("Количество спецсимволов: ", password_data["special_chars"], "\n\n")

help_with_password(password_data["lenght"], password_data["digits"], password_data["lower_chars"], password_data["upper_chars"], password_data["special_chars"])