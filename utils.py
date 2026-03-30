import pandas as pd
import matplotlib.pyplot as plt


def compute_results(served_patients, doctors, simulation_time):
    data = []

    for patient in served_patients:
        data.append(
            {
                "patient_id": patient.patient_id,
                "arrival_time": patient.arrival_time,
                "priority": patient.priority,
                "service_time": patient.service_time,
                "start_time": patient.start_time,
                "end_time": patient.end_time,
                "waiting_time": patient.waiting_time,
            }
        )

    df = pd.DataFrame(data)

    if df.empty:
        return df, {
            "average_waiting_time": None,
            "max_waiting_time": None,
            "patients_served": 0,
            "doctor_utilization": None,
        }

    average_waiting_time = df["waiting_time"].mean()
    max_waiting_time = df["waiting_time"].max()
    patients_served = len(df)

    total_busy = sum(doctor.total_busy_time for doctor in doctors)
    doctor_utilization = total_busy / (len(doctors) * simulation_time)

    metrics = {
        "average_waiting_time": average_waiting_time,
        "max_waiting_time": max_waiting_time,
        "patients_served": patients_served,
        "doctor_utilization": doctor_utilization,
    }

    return df, metrics


def summarize_multiple_runs(metrics_list):
    df = pd.DataFrame(metrics_list)

    summary = {
        "mean_average_waiting_time": df["average_waiting_time"].mean(),
        "std_average_waiting_time": df["average_waiting_time"].std(),
        "mean_max_waiting_time": df["max_waiting_time"].mean(),
        "mean_patients_served": df["patients_served"].mean(),
        "mean_doctor_utilization": df["doctor_utilization"].mean(),
    }

    return df, summary


def plot_strategy_comparison(fcfs_summary, priority_summary):
    strategies = ["FCFS", "Priority"]
    avg_waiting = [
        fcfs_summary["mean_average_waiting_time"],
        priority_summary["mean_average_waiting_time"],
    ]

    plt.figure(figsize=(8, 5))
    plt.bar(strategies, avg_waiting)
    plt.ylabel("Mean Average Waiting Time")
    plt.title("Comparison of Scheduling Strategies")
    plt.tight_layout()
    plt.show()