class PatientAgent:
    def __init__(self, patient_id, arrival_time, priority, service_time):
        self.patient_id = patient_id
        self.arrival_time = arrival_time
        self.priority = priority
        self.service_time = service_time

        self.start_time = None
        self.end_time = None
        self.waiting_time = None

    def __repr__(self):
        return (
            f"PatientAgent(id={self.patient_id}, arrival={self.arrival_time}, "
            f"priority={self.priority}, service={self.service_time})"
        )


class DoctorAgent:
    def __init__(self, doctor_id):
        self.doctor_id = doctor_id
        self.is_busy = False
        self.current_patient = None
        self.total_busy_time = 0

    def __repr__(self):
        return f"DoctorAgent(id={self.doctor_id})"