import csv

def check_csv_structure():
    try:
        with open("tree-cover-loss.csv", "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            header = next(reader)
            print(f"Header loaded ({len(header)} columns):")
            print(header)

            print("\n Sample rows:")
            for row in reader:
              print(row)

    except FileNotFoundError:
        print("File not found.")

check_csv_structure()
