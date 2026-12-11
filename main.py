import csv
import os

print("================================")
print("       PET CARE SYSTEM")
print("================================")
print("Welcome to Pet Care System!")
def register_pet():
    print("\n========== PET REGISTRATION ==========")

    owner_name = input("Enter Owner Name: ")
    phone = input("Enter Phone Number: ")
    pet_name = input("Enter Pet Name: ")

    pet_type = input("Enter Pet Type (Dog/Cat): ").strip().capitalize()
    if pet_type not in ["Dog", "Cat"]:
        print("Invalid Pet Type!")
        return

    breed = input("Enter Pet Breed: ")

    try:
        age = int(input("Enter Pet Age: "))

        if age < 0:
            print("Age cannot be negative!")
            return

    except ValueError:
        print("Please enter a valid age!")
        return

    file_exists = os.path.isfile("pets.csv")

    with open("pets.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Owner Name", "Phone", "Pet Name",
                "Pet Type", "Breed", "Age"
            ])

        writer.writerow([
            owner_name, phone, pet_name,
            pet_type, breed, age
        ])

    print("\nPet Registered Successfully!")

def view_all_pets():
    print("\n========== ALL REGISTERED PETS ==========")

    try:
        with open("pets.csv", "r") as file:
            reader = csv.reader(file)
            next(reader,None)

            found = False

            for row in reader:
                print(row)
                found = True

            if not found:
                print("No pets registered yet!")

    except FileNotFoundError:
        print("No pet records found!")

def search_pet():
    print("\n========== SEARCH PET ==========")

    search_name = input("Enter Pet Name: ").strip().lower()

    found = False

    try:
        with open("pets.csv", "r") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                if row[2].strip().lower() == search_name:
                    print("\nPet Found!")
                    print("Owner Name:", row[0])
                    print("Phone:", row[1])
                    print("Pet Name:", row[2])
                    print("Pet Type:", row[3])
                    print("Breed:", row[4])
                    print("Age:", row[5])
                    found = True

            if not found:
                print("Pet Not Found!")

    except FileNotFoundError:
        print("No pet records found!")

def book_appointment():
    print("\n========== BOOK APPOINTMENT ==========")

    pet_name = input("Enter Pet Name: ")
    owner_name = input("Enter Owner Name: ")
    appointment_date = input("Enter Appointment Date (DD-MM-YYYY): ")
    reason = input("Enter Appointment Reason: ")

    file_exists = os.path.isfile("appointments.csv")

    with open("appointments.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Pet Name",
                "Owner Name",
                "Appointment Date",
                "Reason"
            ])

        writer.writerow([
            pet_name,
            owner_name,
            appointment_date,
            reason
        ])

    print("\nAppointment Booked Successfully!")

def view_appointments():
    print("\n========== ALL APPOINTMENTS ==========")

    try:
        with open("appointments.csv", "r") as file:
            reader = csv.reader(file)
            next(reader, None)

            found = False

            for row in reader:
                print(row)
                found = True

            if not found:
                print("No appointments found!")

    except FileNotFoundError:
        print("No appointment records found!")

def vaccination_record():
    print("\n========== VACCINATION RECORD ==========")

    pet_name = input("Enter Pet Name: ")
    vaccine_name = input("Enter Vaccine Name: ")
    vaccine_date = input("Enter Vaccination Date (DD-MM-YYYY): ")
    next_date = input("Enter Next Vaccination Date (DD-MM-YYYY): ")

    file_exists = os.path.isfile("vaccination.csv")

    with open("vaccination.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Pet Name",
                "Vaccine Name",
                "Vaccination Date",
                "Next Vaccination Date"
            ])

        writer.writerow([
            pet_name,
            vaccine_name,
            vaccine_date,
            next_date
        ])

    print("\nVaccination Record Saved Successfully!")

def main_menu():
     while True:
        print("\n========== PET CARE SYSTEM ==========")
        print("1. Register New Pet")
        print("2. View All Pets")
        print("3. Search Pet")
        print("4. Book Appointment")
        print("5. Vaccination Record")
        print("6. View All Appointments")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            register_pet()

        elif choice == "2":
            view_all_pets()

        elif choice == "3":
            search_pet()

        elif choice == "4":
            book_appointment()

        elif choice == "5":
            vaccination_record()

        elif choice == "6":
             view_appointments()
        elif choice == "7":
             print("Thank you for using Pet Care System!")
             break

main_menu()