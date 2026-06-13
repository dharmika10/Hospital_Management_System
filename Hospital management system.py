from abc import ABC, abstractmethod
class DoctorNotFoundException(Exception):pass
class PatientNotFoundException(Exception):pass
class AppointmentAlreadyExistsException(Exception):pass
class InvalidAgeException(Exception):pass
class InvalidFeeException(Exception):pass
class Person(ABC):
    def __init__(self, id, name, age, phone):
        if age <= 0:
            raise InvalidAgeException("Age must be greater than 0")
        self.id = id
        self.name = name
        self.age = age
        self.phone = phone
    @abstractmethod
    def display_details(self):
        pass
class Doctor(Person):
    def __init__(self, doctor_id, name, age, phone, specialization, fee):
        super().__init__(doctor_id, name, age, phone)
        if fee <= 0:
            raise InvalidFeeException("Fee must be greater than 0")
        self.specialization = specialization
        self.__consultation_fee = fee 
    def get_fee(self):
        return self.__consultation_fee
    def set_fee(self, fee):
        self.__consultation_fee = fee
    def display_details(self):
        print(f"Doctor ID: {self.id}, Name: {self.name}, "
              f"Specialization: {self.specialization}, Fee: {self.__consultation_fee}")
class Patient(Person):
    def __init__(self, patient_id, name, age, phone, disease):
        super().__init__(patient_id, name, age, phone)
        self.disease = disease
        self.status = "Admitted"
        self.__medical_history = [] 
    def add_history(self, record):
        self.__medical_history.append(record)
    def get_history(self):
        return self.__medical_history
    def display_details(self):
        print(f"Patient ID: {self.id}, Name: {self.name}, "
              f"Disease: {self.disease}, Status: {self.status}")
doctors = {}
patients = {}
appointments = []
diseases = set()
def add_doctor():
    try:
        did = input("Enter Doctor ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        phone = input("Enter Phone: ")
        spec = input("Enter Specialization: ")
        fee = int(input("Enter Fee: "))
        if did in doctors:
            print("Doctor already exists!")
            return
        doctor = Doctor(did, name, age, phone, spec, fee)
        doctors[did] = doctor
        print("Doctor added successfully!")
    except Exception as e:
        print("Error:", e)
def add_patient():
    try:
        pid = input("Enter Patient ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        phone = input("Enter Phone: ")
        disease = input("Enter Disease: ")
        if pid in patients:
            print("Patient already exists!")
            return
        patient = Patient(pid, name, age, phone, disease)
        patients[pid] = patient
        diseases.add(disease)
        print("Patient added successfully!")
    except Exception as e:
        print("Error:", e)
def view_doctors():
    for d in doctors.values():
        d.display_details()
def view_patients():
    for p in patients.values():
        p.display_details()
def search_doctor():
    did = input("Enter Doctor ID: ")
    if did not in doctors:
        raise DoctorNotFoundException("Doctor not found")
    doctors[did].display_details()
def search_patient():
    pid = input("Enter Patient ID: ")
    if pid not in patients:
        raise PatientNotFoundException("Patient not found")
    patients[pid].display_details()
def book_appointment():
    try:
        aid = input("Enter Appointment ID: ")
        did = input("Enter Doctor ID: ")
        pid = input("Enter Patient ID: ")
        date = input("Enter Date: ")
        time = input("Enter Time: ")
        if did not in doctors:
            raise DoctorNotFoundException()
        if pid not in patients:
            raise PatientNotFoundException()
        for a in appointments:
            if a["date"] == date and a["time"] == time:
                raise AppointmentAlreadyExistsException()
        appointments.append({
            "id": aid,
            "doctor": did,
            "patient": pid,
            "date": date,
            "time": time
        })
        print("Appointment booked!")
    except Exception as e:
        print("Error:", e)
def view_appointments():
    for a in appointments:
        print(a)
def add_treatment():
    pid = input("Enter Patient ID: ")
    if pid not in patients:
        raise PatientNotFoundException()
    record = input("Enter Treatment: ")
    patients[pid].add_history(record)
    print("Treatment added!")
def view_history():
    pid = input("Enter Patient ID: ")
    if pid not in patients:
        raise PatientNotFoundException()
    print(patients[pid].get_history())
def generate_bill():
    try:
        pid = input("Enter Patient ID: ")
        if pid not in patients:
            raise PatientNotFoundException()
        did = input("Enter Doctor ID: ")
        doc = doctors[did]
        med = int(input("Medicine Charges: "))
        lab = int(input("Lab Charges: "))
        total = doc.get_fee() + med + lab
        print("Total Bill:", total)
    except Exception as e:
        print("Error:", e)
def discharge():
    pid = input("Enter Patient ID: ")
    if pid not in patients:
        raise PatientNotFoundException()
    patients[pid].status = "Discharged"
    print("Patient discharged!")
def reports():
    print("Total Doctors:", len(doctors))
    print("Total Patients:", len(patients))
    print("Total Appointments:", len(appointments))
    print("Diseases:", diseases)
while True:
    print("\n--- HOSPITAL MANAGEMENT SYSTEM ---")
    print("1. Add Doctor")
    print("2. Add Patient")
    print("3. View Doctors")
    print("4. View Patients")
    print("5. Search Doctor")
    print("6. Search Patient")
    print("7. Book Appointment")
    print("8. View Appointments")
    print("9. Add Treatment")
    print("10. View Treatment History")
    print("11. Generate Bill")
    print("12. Discharge Patient")
    print("13. Reports")
    print("14. Exit")
    choice = input("Enter choice: ")
    try:
        if choice == '1':
            add_doctor()
        elif choice == '2':
            add_patient()
        elif choice == '3':
            view_doctors()
        elif choice == '4':
            view_patients()
        elif choice == '5':
            search_doctor()
        elif choice == '6':
            search_patient()
        elif choice == '7':
            book_appointment()
        elif choice == '8':
            view_appointments()
        elif choice == '9':
            add_treatment()
        elif choice == '10':
            view_history()
        elif choice == '11':
            generate_bill()
        elif choice == '12':
            discharge()
        elif choice == '13':
            reports()
        elif choice == '14':
            print("Exiting...")
            break
        else:
            print("Invalid choice!")
    except Exception as e:
        print("Error:", e)