# Chapter 4 – Message Passing Interface (MPI)

## Project: Distributed Smart City Disaster Analysis System

### Overview
This project demonstrates distributed parallel processing using Python's mpi4py library. Four independent MPI processes analyse disaster-related readings from four city districts, exchange information, and generate a combined risk report.

### Concepts Implemented

| Concept | Implementation |
|---|---|
| MPI processes and ranks | Identifies each process using its rank. |
| Point-to-point communication | Exchanges emergency alerts between processes. |
| Deadlock prevention | Uses sendrecv() for safe two-way communication. |
| Broadcast | Shares the emergency threshold with all processes. |
| Scatter | Distributes district readings among processes. |
| Gather | Collects district risk results at process 0. |
| Reduction | Calculates city-wide rainfall and water-level totals using MPI.SUM. |
| All-to-all | Exchanges coordination data between all processes. |
| Virtual topology | Arranges four processes in a 2 × 2 Cartesian grid. |
| Barrier | Synchronizes processes before the final report. |

### Execution Workflow
1. Start four MPI processes.
2. Broadcast the emergency threshold.
3. Distribute district readings using Scatter.
4. Calculate local district risk scores.
5. Collect results using Gather and calculate totals using Reduce.
6. Exchange coordination data using Alltoall.
7. Send emergency alerts using point-to-point communication.
8. Exchange status messages using sendrecv().
9. Create a 2 × 2 virtual process topology.
10. Synchronize processes and display the final report.

### Requirements
- Python 3
- NumPy
- mpi4py
- An MPI implementation and launcher, such as Microsoft MPI on Windows.

### Installation

Install the Python dependencies:

```powershell
python -m pip install mpi4py numpy
```

Install an MPI runtime separately:

- **Windows:** Microsoft MPI (MS-MPI), including its runtime.
- **Linux:** An MPI implementation such as Open MPI or MPICH.

The MPI launcher (`mpiexec`) is required to execute the program with multiple processes. Installing mpi4py alone does not necessarily provide this launcher.

### Running the Project

From the main repository directory, execute:

```powershell
mpiexec -n 4 python ".\Chapter 4\implementation.py"
```

The `-n 4` argument starts four MPI processes.

### Expected Results
The program analyses four districts and displays:
- District-wise disaster risk scores.
- City-wide rainfall and water-level totals.
- Messages exchanged between MPI processes.
- The 2 × 2 virtual process topology.
- A final disaster analysis report.

The order of process output may vary because processes execute independently.

### Learning Outcome
This implementation demonstrates distributed communication, collective operations, synchronization, deadlock prevention, and virtual process topologies using MPI.

### Technologies
- Python 3
- mpi4py
- NumPy
- MPI
- Git and GitHub
