import random
import simpy

from agents import PatientAgent, DoctorAgent
from scheduler import SchedulerAgent


class ClinicSimulation:
    def __init__(
        self,
        env,
        num_doctors=2,
        num_patients=30,
        strategy="fcfs",
        random_seed=42,
        verbose=False,
    ):
        self.env = env
        self.num_doctors = num_doctors
        self.num_patients = num_patients
        self.scheduler = SchedulerAgent(strategy=strategy)
        self.verbose = verbose

        random.seed(random_seed)

        self.doctors = [DoctorAgent(i + 1) for i in range(num_doctors)]
        self.waiting_queue = []
        self.served_patients = []

    def log(self, message):
        if self.verbose:
            print(message)

    def generate_priority(self):
        return random.choices(
            population=["low", "medium", "high"],
            weights=[0.5, 0.3, 0.2],
            k=1,
        )[0]

    def generate_service_time(self):
        return random.randint(5, 20)

    def patient_arrival_process(self):
        for patient_id in range(1, self.num_patients + 1):
            interarrival_time = random.randint(1, 5)
            yield self.env.timeout(interarrival_time)

            patient = PatientAgent(
                patient_id=patient_id,
                arrival_time=self.env.now,
                priority=self.generate_priority(),
                service_time=self.generate_service_time(),
            )

            self.waiting_queue.append(patient)
            self.log(
                f"[Time {self.env.now}] Patient {patient.patient_id} arrived "
                f"(priority={patient.priority}, service={patient.service_time})"
            )

    def doctor_process(self, doctor):
        while True:
            if self.waiting_queue:
                patient = self.scheduler.select_next_patient(self.waiting_queue)

                doctor.is_busy = True
                doctor.current_patient = patient

                patient.start_time = self.env.now
                patient.waiting_time = patient.start_time - patient.arrival_time

                self.log(
                    f"[Time {self.env.now}] Doctor {doctor.doctor_id} started "
                    f"Patient {patient.patient_id} "
                    f"(wait={patient.waiting_time}, priority={patient.priority})"
                )

                yield self.env.timeout(patient.service_time)

                patient.end_time = self.env.now
                self.served_patients.append(patient)

                doctor.total_busy_time += patient.service_time
                doctor.is_busy = False
                doctor.current_patient = None

                self.log(
                    f"[Time {self.env.now}] Doctor {doctor.doctor_id} finished "
                    f"Patient {patient.patient_id}"
                )
            else:
                yield self.env.timeout(1)

    def run(self, until=200):
        self.env.process(self.patient_arrival_process())

        for doctor in self.doctors:
            self.env.process(self.doctor_process(doctor))

        self.env.run(until=until)