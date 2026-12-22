log_name = input("Enter file name: ")

def log_lines_type_counter(log):
    with open(log, "r", encoding=None) as f:
        content = f.read()
        lines = content.splitlines()

    info_counter = 0
    warning_counter = 0
    error_counter = 0
    total_amount_of_lines = 0

    for line in lines:
        total_amount_of_lines += 1

        if line.startswith("INFO "):
            info_counter += 1
        if line.startswith("WARNING"):
            warning_counter += 1
        if line.startswith("ERROR"):
            error_counter += 1

    log_lines_type_amount = {
        "info" : info_counter,
        "warning" : warning_counter,
        "error" : error_counter,
        "total" : total_amount_of_lines

    }

    return log_lines_type_amount

log_lines_type_amount = log_lines_type_counter(log_name)

print("Total lines: ", log_lines_type_amount["total"])
print("INFO: ", log_lines_type_amount["info"])
print("ERROR: ", log_lines_type_amount["error"])
print("WARNING: ", log_lines_type_amount["warning"])
