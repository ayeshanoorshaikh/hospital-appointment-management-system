# Hospital Appointment Management System

**Course:** Python OOP
**Student Name:** Ayesha Noor
**Roll No:** AI-893275

## 1. Project Description
This is a terminal-based Hospital Appointment Management System written in Python
using Object-Oriented Programming. It lets the user register patients and doctors,
view them, book appointments and cancel appointments through a simple menu.
No database or file handling is used; all data is stored in lists while the
program is running.

## 2. Project Structure

HospitalManagementSystem/
    patient.py    -> Patient class
    doctor.py     -> Doctor class
    hospital.py   -> Hospital class (main logic)
    main.py       -> Menu-driven program (run this file)
    README.md


## 3. Classes
| File | Class | Attributes | Methods |
|------|-------|-----------|---------|
| patient.py | Patient | patient_id, name, age, appointments (list) | display_patient() |
| doctor.py | Doctor | doctor_id, name, specialization, available (True) | display_doctor() |
| hospital.py | Hospital | patients (list), doctors (list) | add_patient(), add_doctor(), show_patients(), show_doctors(), book_appointment(), cancel_appointment(), show_available_doctors() (bonus) |

## 4. How to Run
Make sure Python 3 is installed, open a terminal inside the project folder and run:


python main.py


## 5. Menu Options

1. Register Patient
2. Add Doctor
3. Show Patients
4. Show Doctors
5. Book Appointment
6. Cancel Appointment
7. Exit
8. Show Available Doctors (Bonus)


## 6. Features
- Register patients and doctors (duplicate IDs are rejected).
- Display all patients and doctors; a message is shown if a list is empty.
- Book an appointment only if both the patient and doctor exist and the doctor is available.
- On booking, `doctor.available` becomes `False` and the doctor ID is added to `patient.appointments`.
- Cancel an appointment only if it belongs to that patient; the doctor ID is removed and the doctor becomes available again.
- Each doctor can have only one active appointment at a time.
- IDs are integers; invalid (non-numeric) input is rejected and asked again.
- Bonus: display only the available doctors.

## 7. Validation Handled
- Duplicate patient ID or doctor ID
- Unknown patient ID or doctor ID
- Booking with an unavailable doctor
- Cancelling an appointment that does not belong to the patient
- Showing patients/doctors when the list is empty
- Non-numeric input for IDs and age

## 8. Sample Test Cases
| # | Test | Expected Output |
|---|------|-----------------|
| 1 | Register patient ID 1 | Patient registered successfully! |
| 2 | Register patient ID 1 again | Patient ID already exists! |
| 3 | Add doctor ID 10 | Doctor added successfully! |
| 4 | Book patient 1 with doctor 10 | Appointment booked successfully! |
| 5 | Book another patient with doctor 10 | Doctor is not available! |
| 6 | Book with unknown patient ID | Patient not found! |
| 7 | Book with unknown doctor ID | Doctor not found! |
| 8 | Cancel by a different patient | This patient has no appointment with this doctor! |
| 9 | Cancel by patient 1 with doctor 10 | Appointment cancelled successfully! |

(Screenshots of the terminal tests are included in the submission.

## 9. Concepts Used
Constructors, classes and objects, object lists, imports, for loops, if/else,
break, return, append() and remove().

## How to run
    python main.py
