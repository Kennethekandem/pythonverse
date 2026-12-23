import csv

print("------- load math equation csv --------")

rows = ["name", "email", "city"]
dummy_data = [
                ["John", 25, "New York"],
                ["Maria", 28, "Madrid"],
                ["Mike", 32, "San Francisco"]
            ]


def load_file():
    try:
        with open("math_compile.csv", encoding='utf-8') as math_file:
            rows = list(csv.DictReader(math_file))
    except FileNotFoundError:
        print("file not found")

    return [row for row in rows]

def update_file():

    update  = input("Do you want to update the csv file? (y/n): ")
    if(update.lower() == 'y'):
        update_file()
    else:
        print("No changes made to the csv file.")

    with open("math_compile.csv", 'a', newline='', encoding='utf-8') as update_math_file:
            writer = csv.writer(update_math_file)
            # writer.writerow(rows)

            use_default = input("Do you want to inject dummy data? (y/n): ")
            if(use_default.lower() == 'y'):
                writer.writerows(dummy_data)
            else:
                name = input("Input name: ")
                age = input("Input age: ")
                city = input("Input city: ")
                if(name != "" and age != "" and city != ""):
                    writer.writerow([name, age, city])

def filter(type, filter):
    rows = load_file()
    print(rows)
    for row in rows:
        if row[type] == filter:
            print(row)

def rows():
    return rows
