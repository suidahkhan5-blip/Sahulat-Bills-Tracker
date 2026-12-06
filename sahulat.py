import csv

FILE = "bills.csv"

def add_bill():
    name = input("Bill ka naam (Bijli/Gas/Pani): ")
    amount = input("Amount (PKR): ")
    
    try:
        amount = float(amount)
    except:
        print("Galat amount! Number likho.")
        return

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, amount])
    print("Bill save ho gaya!")

def view_bills():
    try:
        with open(FILE) as f:
            reader = csv.reader(f)
            total = 0
            for row in reader:
                print(row[0], "-", row[1], "PKR")
                total = total + float(row[1])
            print("Total:", total, "PKR")
    except:
        print("Abhi koi bill nahi hai.")

while True:
    print("\n--- SAHULAT Bills Tracker ---")
    print("1. Add Bill")
    print("2. View Bills")
    print("3. Exit")
    choice = input("Choice likho (1/2/3): ")

    if choice == "1":
        add_bill()
    elif choice == "2":
        view_bills()
    elif choice == "3":
        print("Allah Hafiz!")
        break
    else:
        print("Galat choice! 1, 2 ya 3 likho.")
