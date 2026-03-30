# Multi-Agent Patient Waiting Time Optimization

A simple healthcare simulation project in Python for analyzing how different scheduling strategies affect patient waiting time in a clinic.

## Project idea

This project simulates a small clinic where patients arrive over time, wait in a queue, and are assigned to available doctors.

The goal is to compare scheduling strategies and evaluate their impact on:

- average patient waiting time
- maximum waiting time
- number of patients served
- doctor utilization

## Problem

In a real clinic, patients do not arrive at the same time, doctors are limited, and some patients may need more urgent care than others.

This project asks:

**Which scheduling strategy leads to better patient flow and lower waiting time?**

## Strategies compared

### 1. FCFS
First Come, First Served

Patients are seen in the order they arrive.

### 2. Priority-Based
Patients with higher priority are seen first.

Priority levels:

- high
- medium
- low

## Multi-agent aspect

This project is modeled as a simple multi-agent system:

- **PatientAgent**: represents each patient
- **DoctorAgent**: represents each doctor
- **SchedulerAgent**: decides which patient should be seen next

These agents interact inside the clinic simulation environment.

## Project structure

```text
patient_waiting_time_multiagent/
├── venv/
├── main.py
├── agents.py
├── scheduler.py
├── simulation.py
├── utils.py
├── README.md
└── requirements.txt