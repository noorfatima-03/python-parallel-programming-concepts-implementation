# Chapter 6 – Distributed Communication and Task Execution

## Project: Distributed Emergency Response Coordination System

### Overview
This project demonstrates distributed communication and asynchronous task execution using Python sockets, Pyro4, and Celery.

It simulates an emergency response system in which different departments exchange disaster reports, request remote risk calculations, and process emergency reports in the background.

### Concepts Implemented

| Concept | Implementation |
|---|---|
| Socket server and client | Transfers emergency reports between the weather department and control centre. |
| Socket communication | Sends messages and receives server acknowledgements. |
| Pyro4 remote objects | Allows a client to call a remote emergency risk calculation service. |
| Pyro4 name server | Registers and locates remote services by name. |
| Chain topology | Forwards an emergency message through three remote service nodes. |
| Celery tasks | Executes emergency report calculations asynchronously. |
| Message broker | Queues tasks for execution by a separate Celery worker. |

### Execution Workflow
1. The weather department sends an emergency report to the control centre using sockets.
2. The control centre requests remote risk analysis through Pyro4.
3. The emergency message is forwarded through a chain of three Pyro4 services.
4. An emergency report task is submitted to Celery.
5. The Celery worker processes the task and returns the result.

### Requirements
- Python 3
- Pyro4
- Celery
- RabbitMQ message broker

Install Python dependencies:

```powershell
python -m pip install Pyro4 celery
```

RabbitMQ must also be installed and running for Celery tasks. The Pyro4 examples require a running Pyro name server.

### Running the Socket Example

```powershell
python ".\Chapter 6\implementation.py"
```

### Running the Pyro4 Remote Service

Open separate terminals from the Chapter 6 folder.

Terminal 1 – Start the Pyro name server:

```powershell
pyro4-ns
```

Terminal 2 – Start the remote service:

```powershell
python pyro_server.py
```

Terminal 3 – Run the client:

```powershell
python pyro_client.py
```

### Running the Pyro4 Chain Topology

Keep the Pyro name server running.

Open three additional terminals in the Chapter 6 folder:

```powershell
python pyro_chain_server.py 1
```

```powershell
python pyro_chain_server.py 2
```

```powershell
python pyro_chain_server.py 3
```

In another terminal, run:

```powershell
python pyro_chain_client.py
```

### Running the Celery Example

Start RabbitMQ and ensure it is listening on its default AMQP port.

Open a terminal in the Chapter 6 folder and start the worker:

```powershell
celery -A celery_tasks worker --loglevel=info --pool=solo
```

Open another terminal and submit a task:

```powershell
python celery_submit.py
```

### Expected Results
- Socket client and server exchange an emergency report.
- Pyro4 client receives a remote disaster risk calculation.
- Three Pyro4 nodes forward an emergency message.
- Celery worker processes an asynchronous emergency report task.

### Learning Outcome
This implementation demonstrates network socket communication, remote object invocation, distributed service coordination, message brokers, and asynchronous task execution.

### Technologies
- Python 3
- Socket
- Pyro4
- Celery
- RabbitMQ
- Git and GitHub
