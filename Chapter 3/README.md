# Chapter 3 – Process-Based Parallelism

## Project: Smart City Disaster Monitoring and Emergency Response System

### Overview
This project demonstrates Python multiprocessing through a simulated smart city disaster monitoring system. It collects rainfall, water level, wind speed, and affected population data from eight city districts, processes readings in parallel, identifies high-risk areas, and coordinates emergency responses.

### Concepts Implemented

| Concept | Implementation |
|---|---|
| Process creation and spawning | Creates independent processes using the spawn method. |
| Process naming | Assigns meaningful names to processes for identification. |
| Process subclassing | SensorProducer and SensorWorker inherit from multiprocessing.Process. |
| Queue | Transfers sensor readings between producer and worker processes. |
| Lock and shared Value | Safely maintains the total processed readings counter. |
| Process Pool | Calculates district flood-risk scores in parallel. |
| Pipe | Sends critical alerts to the emergency dispatcher and receives acknowledgements. |
| Barrier | Synchronizes two emergency response teams before deployment. |
| Daemon process and Event | Runs and stops background weather monitoring. |
| Non-daemon process | Generates the final city disaster report. |
| Process termination | Detects and terminates an unresponsive sensor process. |
| join() and is_alive() | Waits for processes and checks their execution status. |

### Execution Workflow
1. Start background weather monitoring.
2. Collect sensor readings from eight districts.
3. Distribute readings among three worker processes through a Queue.
4. Calculate flood-risk scores using a four-process Pool.
5. Send critical alerts to the dispatcher through a Pipe.
6. Synchronize two emergency teams using a Barrier.
7. Generate the final report and shut down background processes.

### Running the Project

Make sure Python 3 is installed. Open PowerShell in the main repository directory and run:

```powershell
python ".\Chapter 3\implementation.py"
```

### Expected Results
The program processes eight district readings and identifies:

- 5 critical districts
- 5 emergency alerts dispatched
- 2 emergency response teams deployed

Actual process message order may vary because multiprocessing tasks execute independently.

### Learning Outcome
This implementation demonstrates how Python multiprocessing supports parallel execution, inter-process communication, synchronization, shared data management, background processing, and process termination.

### Technologies
- Python 3
- multiprocessing
- Git and GitHub
