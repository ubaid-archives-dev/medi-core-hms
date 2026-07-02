# --- 1. COMPOSITION: MEDICAL RECORD CLASS ---
class MedicalRecord:
    """
    Encapsulates the sensitive medical details of a patient.
    Demonstrates Encapsulation by using private attributes (__).
    """

    def __init__(self):
        self.__surgeries = []
        self.__medications = []
        self.__checkup_notes = []
        self.is_admitted = False
        self.ward_name = "Not Admitted"

    def add_checkup(self, note):
        if note:
            self.__checkup_notes.append(note)

    def add_surgery(self, surgery_name):
        if surgery_name:
            self.__surgeries.append(surgery_name)

    def add_medication(self, med_name):
        """Logic to distinguish between current and historical medication."""
        if med_name:
            for med in self.__medications:
                med["status"] = "Previous"
            self.__medications.append({"name": med_name, "status": "Current"})

    def get_full_report(self):
        """This formats the list into a more proffesional manner instead of [] only , is shown."""
        surgeries_str = ", ".join(
            self.__surgeries) if self.__surgeries else "None"
        current_list = [m["name"]
                        for m in self.__medications if m["status"] == "Current"]
        history_list = [m["name"]
                        for m in self.__medications if m["status"] == "Previous"]

        status_info = f"Admitted to {self.ward_name}" if self.is_admitted else "Out-patient"

        return (f"--- CLINICAL RECORD ---\n"
                f"Status: {status_info}\n"
                f"Findings: {' | '.join(self.__checkup_notes) if self.__checkup_notes else 'No clinical notes'}\n"
                f"Surgical History: {surgeries_str}\n"
                f"Currently Prescribed: {', '.join(current_list) if current_list else 'None'}\n"
                f"Medication History: {', '.join(history_list) if history_list else 'None'}")


# --- 2. INHERITANCE: PERSON BASE CLASS AND SUBCLASSES ---
class Person:
    """Abstraction is shown here"""

    def __init__(self, name, person_id):
        self.name = name
        self.person_id = person_id

    def display_info(self):
        raise NotImplementedError("Subclasses must implement display_info()")


class Doctor(Person):
    def __init__(self, name, person_id, specialty):
        super().__init__(name, person_id)
        self.specialty = specialty

    def display_info(self):
        return f"[Doctor] ID: {self.person_id} | Dr. {self.name} | Specialty: {self.specialty}"


class Nurse(Person):
    def __init__(self, name, person_id, shift):
        super().__init__(name, person_id)
        self.shift = shift

    def display_info(self):
        return f"[Nurse] ID: {self.person_id} | {self.name} | Current Shift: {self.shift}"


class Patient(Person):
    def __init__(self, name, person_id, ailment):
        super().__init__(name, person_id)
        self.ailment = ailment
        self.record = MedicalRecord()

    def display_info(self):
        return f"[Patient] ID: {self.person_id} | {self.name} | Ailment: {self.ailment}"


# --- 3. INFRASTRUCTURE: WARD CLASS ---
class Ward:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.patients = []


# --- 4. CONTROLLER: HOSPITAL MANAGEMENT SYSTEM ---
class HospitalSystem:
    def __init__(self):
        self.patients = {}
        self.doctors = {}
        self.nurses = {}
        self.wards = {}

    def run(self):
        while True:
            print("\n" + "="*50)
            print("     MEDI-CORE HOSPITAL MANAGEMENT SYSTEM")
            print("="*50)
            print("1. Register New Patient       6.  Add Consult Notes & Meds")
            print("2. Add New Doctor             7.  View Full Directory")
            print("3. Add New Nurse              8.  View Patient Medical Report")
            print("4. Create New Ward            9.  REMOVE STAFF OR WARD")
            print("5. Ward Management            10. EXIT SYSTEM")
            print("   (Admit/Discharge)")

            choice = input("\nSelect Option (1-10): ")

            # --- Registration Logic ---
            if choice == '1':
                pid = input("Enter Patient ID: ")
                name = input("Enter Patient Name: ")
                ail = input("Enter Ailment: ")
                self.patients[pid] = Patient(name, pid, ailment=ail)
                print(f"Success: {name} registered.")

            elif choice == '2':
                did = input("Enter Doctor ID: ")
                name = input("Enter Doctor Name: ")
                spec = input("Enter Specialty: ")
                self.doctors[did] = Doctor(name, did, spec)
                print(f"Success: Dr. {name} added.")

            elif choice == '3':
                nid = input("Enter Nurse ID: ")
                name = input("Enter Nurse Name: ")
                shift = input("Enter Shift (Day/Night): ")
                self.nurses[nid] = Nurse(name, nid, shift)
                print(f"Success: Nurse {name} added.")

            elif choice == '4':
                wname = input("Enter Ward Name: ")
                cap = int(input("Enter Bed Capacity: "))
                self.wards[wname] = Ward(wname, cap)
                print(f"Success: Ward '{wname}' created.")

            # --- Operational Logic (Ward Management) ---
            elif choice == '5':
                print("\nA: Admit Patient to Ward | B: Discharge Patient from Ward")
                sub = input("Select Sub-option: ").upper()

                if sub == 'A':
                    pid = input("Enter Patient ID: ")
                    wname = input("Enter Ward Name: ")
                    if pid in self.patients and wname in self.wards:
                        w = self.wards[wname]
                        p = self.patients[pid]
                        if len(w.patients) < w.capacity:
                            w.patients.append(p)
                            p.record.is_admitted = True
                            p.record.ward_name = wname
                            print(f"Success: {p.name} admitted to {wname}.")
                        else:
                            print("Error: Ward is at full capacity.")
                    else:
                        print("Error: Invalid ID or Ward Name.")

                elif sub == 'B':
                    pid = input("Enter Patient ID to discharge: ")
                    if pid in self.patients:
                        p = self.patients[pid]
                        if p.record.is_admitted:
                            self.wards[p.record.ward_name].patients.remove(p)
                        del self.patients[pid]
                        print("Success: Patient discharged and records finalized.")
                    else:
                        print("Error: Patient not found.")
                else:
                    print("Invalid Sub-option.")

            elif choice == '6':
                pid = input("Enter Patient ID: ")
                if pid in self.patients:
                    p = self.patients[pid]
                    p.record.add_checkup(input("Clinical Findings: "))
                    p.record.add_medication(input("New Medication: "))
                    print("Success: Patient records updated.")
                else:
                    print("Error: Patient not found.")

            # --- View/Report Logic ---
            elif choice == '7':
                print("\n--- STAFF & PATIENT DIRECTORY ---")
                for d in self.doctors.values():
                    print(d.display_info())
                for n in self.nurses.values():
                    print(n.display_info())
                for p in self.patients.values():
                    print(p.display_info())
                for w in self.wards.values():
                    print(
                        f"[Ward] {w.name} | Occupancy: {len(w.patients)}/{w.capacity}")

            elif choice == '8':
                pid = input("Enter Patient ID for full report: ")
                if pid in self.patients:
                    p = self.patients[pid]
                    print(f"\n--- REPORT FOR: {p.name} ---")
                    print(p.display_info())
                    print(p.record.get_full_report())
                else:
                    print("Error: Patient not found.")

            # --- Removal Logic ---
            elif choice == '9':
                print("\nA: Remove Doctor | B: Remove Nurse | C: Close Ward")
                sub = input("Select Sub-option: ").upper()
                if sub == 'A':
                    did = input("Doctor ID to remove: ")
                    if did in self.doctors:
                        del self.doctors[did]
                        print("Success: Doctor removed.")
                    else:
                        print("Error: Doctor not found.")
                elif sub == 'B':
                    nid = input("Nurse ID to remove: ")
                    if nid in self.nurses:
                        del self.nurses[nid]
                        print("Success: Nurse removed.")
                    else:
                        print("Error: Nurse not found.")
                elif sub == 'C':
                    wn = input("Ward Name to close: ")
                    if wn in self.wards:
                        if not self.wards[wn].patients:
                            del self.wards[wn]
                            print("Ward closed.")
                        else:
                            print("Error: Cannot close ward with active patients.")
                    else:
                        print("Error: Ward not found.")

            elif choice == '10':
                print("Closing Goodbye!")
                break
            else:
                print("Invalid Input. Please select 1-10.")


# --- 5. EXECUTION GUARD ---
if __name__ == "__main__":
    medi_core = HospitalSystem()
    medi_core.run()
