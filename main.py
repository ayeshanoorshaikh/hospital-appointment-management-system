from hospital import Hospital


def get_int(message):
    # Keeps asking until the user enters a valid integer
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a number only!")


hospital = Hospital()

while True:
    print("\n===== HOSPITAL APPOINTMENT SYSTEM =====")
    print("1. Register Patient")
    print("2. Add Doctor")
    print("3. Show Patients")
    print("4. Show Doctors")
    print("5. Book Appointment")
    print("6. Cancel Appointment")
    print("7. Exit")
    print("8. Show Available Doctors (Bonus)")

    choice = input("Enter your choice: ")

    if choice == "1":
        patient_id = get_int("Patient ID: ")
        name = input("Name: ")
        age = get_int("Age: ")
        hospital.add_patient(patient_id, name, age)

    elif choice == "2":
        doctor_id = get_int("Doctor ID: ")
        name = input("Name: ")
        specialization = input("Specialization: ")
        hospital.add_doctor(doctor_id, name, specialization)

    elif choice == "3":
        hospital.show_patients()

    elif choice == "4":
        hospital.show_doctors()

    elif choice == "5":
        patient_id = get_int("Patient ID: ")
        doctor_id = get_int("Doctor ID: ")
        hospital.book_appointment(patient_id, doctor_id)

    elif choice == "6":
        patient_id = get_int("Patient ID: ")
        doctor_id = get_int("Doctor ID: ")
        hospital.cancel_appointment(patient_id, doctor_id)

    elif choice == "7":
        print("Goodbye!")
        break

    elif choice == "8":
        hospital.show_available_doctors()

    else:
        print("Invalid choice! Try again.")
