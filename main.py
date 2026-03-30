import simpy

from simulation import ClinicSimulation
from utils import compute_results, summarize_multiple_runs, plot_strategy_comparison


def run_one_experiment(strategy, random_seed):
    env = simpy.Environment()

    clinic = ClinicSimulation(
        env=env,
        num_doctors=2,
        num_patients=30,
        strategy=strategy,
        random_seed=random_seed,
        verbose=False,
    )

    simulation_time = 200
    clinic.run(until=simulation_time)

    _, metrics = compute_results(
        served_patients=clinic.served_patients,
        doctors=clinic.doctors,
        simulation_time=simulation_time,
    )

    return metrics


def run_multiple_experiments(strategy, n_runs=30, base_seed=42):
    all_metrics = []

    for i in range(n_runs):
        seed = base_seed + i
        metrics = run_one_experiment(strategy=strategy, random_seed=seed)
        all_metrics.append(metrics)

    runs_df, summary = summarize_multiple_runs(all_metrics)
    return runs_df, summary


if __name__ == "__main__":
    n_runs = 30

    print("\n" + "=" * 60)
    print(f"Running {n_runs} simulations for FCFS")
    print("=" * 60)
    fcfs_runs_df, fcfs_summary = run_multiple_experiments("fcfs", n_runs=n_runs)

    print("\nFCFS Summary:")
    for key, value in fcfs_summary.items():
        print(f"{key}: {value}")

    print("\n" + "=" * 60)
    print(f"Running {n_runs} simulations for Priority")
    print("=" * 60)
    priority_runs_df, priority_summary = run_multiple_experiments("priority", n_runs=n_runs)

    print("\nPriority Summary:")
    for key, value in priority_summary.items():
        print(f"{key}: {value}")

    print("\n" + "=" * 60)
    print("Final Comparison")
    print("=" * 60)
    print("FCFS mean average waiting time:", fcfs_summary["mean_average_waiting_time"])
    print("Priority mean average waiting time:", priority_summary["mean_average_waiting_time"])

    plot_strategy_comparison(fcfs_summary, priority_summary)