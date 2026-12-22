import re


log_name = input("Enter file name: ")
ip_log_name = input("Enter ip log name: ")

def log_lines_type_counter(log):
    with open(log, "r", encoding=None) as f:

        info_counter = 0
        warning_counter = 0
        error_counter = 0
        total_amount_of_lines = 0

        for line in f:
            total_amount_of_lines += 1

            if line.startswith("INFO "):
                info_counter += 1
            if line.startswith("WARNING "):
                warning_counter += 1
            if line.startswith("ERROR "):
                error_counter += 1

    log_lines_type_amount = {
        "info" : info_counter,
        "warning" : warning_counter,
        "error" : error_counter,
        "total" : total_amount_of_lines

    }

    return log_lines_type_amount

def ip_failed_attempts_of_auth_def(log):
    with open(log, "r", encoding=None) as f:

        ip_attempts = {
        }

        for line in f:
            words = line.split()
            ip = re.findall(r"(?:\d{1,3}\.){3}\d{1,3}", line)
            if not ip:
                continue
            attempt = words[1]
            if attempt == "Failed":
                if words[-1] in ip_attempts:
                    ip_attempts[ip[0]] += 1
                else:
                    ip_attempts[ip[0]] = 1

    return ip_attempts


try:
    log_lines_type_amount = log_lines_type_counter(log_name)

    print("Total lines: ", log_lines_type_amount["total"])
    print("INFO: ", log_lines_type_amount["info"])
    print("ERROR: ", log_lines_type_amount["error"])
    print("WARNING: ", log_lines_type_amount["warning"])

except FileNotFoundError:
    print("File not found")

except PermissionError:
    print("You dont have permission")


try:
    ip_failed_attempts_of_auth = ip_failed_attempts_of_auth_def(ip_log_name)

    print("===========================================")
    print("Ip           Failed attempts: ")
    for ip, count in ip_failed_attempts_of_auth.items():
        if count >= 3:
            print(ip,"   ", count, " [SUSPICIOUS]")
        else:
            print(ip,"   ", count)

except FileNotFoundError:
    print("File not found")

except PermissionError:
    print("You dont have permission")