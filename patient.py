class Patient:
    def __init__(self, patient_id, name, age):
        self.patient_id = patient_id    # Unique ID for patient
        self.name = name                # Patient's name
        self.age = age                  # Patient's age
        self.appointments = []          # List to store doctor IDs

    def display_patient(self):
        print("Patient ID   :", self.patient_id)
        print("Name         :", self.name)
        print("Age          :", self.age)
        print("Appointments :", self.appointments)
        print("-" * 30)
