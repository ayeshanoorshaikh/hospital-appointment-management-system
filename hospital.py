from patient import Patient
from doctor import Doctor


class Hospital:
    def __init__(self):
        self.patients = []
        self.doctors = []

    # Register Patient
    def add_patient(self, patient_id, name, age):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                print("Patient ID already exists!")
                return

        patient = Patient(patient_id, name, age)
        self.patients.append(patient)
        print("Patient registered successfully!")

    # Add Doctor
    def add_doctor(self, doctor_id, name, specialization):
        for doctor in self.doctors:
            if doctor.doctor_id == doctor_id:
                print("Doctor ID already exists!")
                return

        doctor = Doctor(doctor_id, name, specialization)
        self.doctors.append(doctor)
        print("Doctor added successfully!")

    # Show All Patients
    def show_patients(self):
        if not self.patients:
            print("No patients found!")
            return
        for patient in self.patients:
            patient.display_patient()

    # Show All Doctors
    def show_doctors(self):
        if not self.doctors:
            print("No doctors found!")
            return
        for doctor in self.doctors:
            doctor.display_doctor()

    # Bonus: Show Only Available Doctors
    def show_available_doctors(self):
        found = False
        for doctor in self.doctors:
            if doctor.available:
                doctor.display_doctor()
                found = True
        if not found:
            print("No available doctors!")

    # Book Appointment
    def book_appointment(self, patient_id, doctor_id):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                for doctor in self.doctors:
                    if doctor.doctor_id == doctor_id:
                        if doctor.available:
                            doctor.available = False
                            patient.appointments.append(doctor_id)
                            print("Appointment booked successfully!")
                        else:
                            print("Doctor is not available!")
                        return
                print("Doctor not found!")
                return
        print("Patient not found!")

    # Cancel Appointment
    def cancel_appointment(self, patient_id, doctor_id):
        for patient in self.patients:
            if patient.patient_id == patient_id:
                if doctor_id in patient.appointments:
                    for doctor in self.doctors:
                        if doctor.doctor_id == doctor_id:
                            patient.appointments.remove(doctor_id)
                            doctor.available = True
                            print("Appointment cancelled successfully!")
                            return
                    print("Doctor not found!")
                    return
                print("This patient has no appointment with this doctor!")
                return
        print("Patient not found!")
