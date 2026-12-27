cpu = 27
ram = 43


def progress_bar(percent):
    length = 20

    amount = (percent // 5)

    spaces = length - amount
    progress = amount * "|"

    progress_bar = f"[{progress}{" " * spaces}]"

    return progress_bar


a = progress_bar(cpu)
b = progress_bar(ram)

print(a)
print(b)
