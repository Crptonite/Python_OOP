class Patient:
    def __init__(self, pid, name):
        self.pid = pid
        self.name = name
        self.diagnoses = {}  # condition → severity

    def add_diagnosis(self, condition, severity):
        self.diagnoses[condition] = severity

    def total_severity(self):
        return sum(self.diagnoses.values())


class Hospital:
    def __init__(self):
        self.patients = {}  # id → Patient

    def add_patient(self, patient):
        self.patients[patient.pid] = patient

    def add_diagnosis(self, pid, condition, severity):
        if pid in self.patients:
            self.patients[pid].add_diagnosis(condition, severity)

    def worst_patient(self):
        if not self.patients:
            return None
        worst = max(self.patients.values(), key=lambda p: p.total_severity())
        return worst.name


# -------------------- TEST --------------------
if __name__ == "__main__":
    h = Hospital()

    p1 = Patient(1, "Alice")
    p1.add_diagnosis("Flu", 4)
    p1.add_diagnosis("Fever", 5)

    p2 = Patient(2, "Bob")
    p2.add_diagnosis("Migraine", 6)

    h.add_patient(p1)
    h.add_patient(p2)

    print("Worst patient:", h.worst_patient())  # Alice (4+5=9)
