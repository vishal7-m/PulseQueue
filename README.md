# PulseQueue &bull; Distributed Job Scheduler & Concurrency Engine

**PulseQueue** is an enterprise-grade, distributed background job scheduling and execution engine built for high concurrency, verifiable reliability, and deep operational observability.

Designed with an infrastructure-console aesthetic (minimal human-touch visual system with vitality emerald green, crimson red, warm amber, and slate obsidian), PulseQueue delivers strict atomic job claiming, configurable exponential backoff retries, dead-letter queue isolation, DAG workflow dependencies, and real-time failure forensics.

---

## What Makes PulseQueue Different

Unlike generic CRUD schedulers, PulseQueue was engineered as an autonomous infrastructure platform:

1. **Strict Atomic Job Claiming (`FOR UPDATE SKIP LOCKED` / WAL Concurrency)**: Zero race conditions or duplicate executions even when high volumes of concurrent workers contend for the queue.
2. **System Pulse Operational Dashboard**: Central operational overview displaying calculated Queue Pressure, Worker Liveness, Throughput, and an empirical **0–100 System Health Score**.
3. **Live Job Flow Visualization**: Real-time visual pipeline displaying jobs transitioning through `QUEUED → SCHEDULED → CLAIMED → RUNNING → COMPLETED / FAILED → RETRYING → DLQ`.
4. **Interactive Worker Map**: Real-time status matrix of worker daemon nodes (ONLINE, STALE, OFFLINE), tracking heartbeat freshness, jobs/min throughput, and CPU/memory telemetry.
5. **Dynamic Queue Pressure Matrix**: Real-time evaluation of queue health (`HEALTHY`, `BUSY`, `BACKLOGGING`, `PAUSED`, `DEGRADED`) calculated from depth, processing velocity, and oldest job transit age.
6. **Oldest Queued Job Age Signal**: Operational telemetry signal measuring the exact wait time of the oldest queued item to expose hidden pipeline bottlenecks and starvation.
7. **Failure Intelligence & Root Cause Grouping**: Automated clustering of runtime errors (timeouts, network drops, payload violations) with blast radius and affected job counts.
8. **Visual Retry Timeline & Forensic Autopsy ("Why Did This Job Fail?")**: Step-by-step retry audit trail with delay backoffs, worker assignments, execution logs, and automated root-cause diagnostics.
9. **Concurrency Hero Test Studio**: Built-in verification engine allowing evaluators to stress-test N jobs across M parallel workers and prove `duplicate_executions == 0`.
10. **Interactive Reliability Lab**: Built-in testbed for fault injection (flaky tasks, priority bursts, delayed executions, workflow DAGs, and worker crash simulations).

---

## High-Level System Architecture

```
┌───────────────────────────────────────────────────────────┐
│     PulseQueue Operations Console (Minimal Human-Touch)   │
│  [System Pulse]  [Worker Map]  [Forensics]  [Event Stream]│
└─────────────────────────────┬─────────────────────────────┘
                              │ REST APIs (Polling 2.5s)
┌─────────────────────────────▼─────────────────────────────┐
│               PulseQueue REST API Server                  │
│   (CRUD, Job Dispatch, Queue Throttle, Health Engine)     │
└──────────────┬─────────────────────────────┬──────────────┘
               │                             │
┌──────────────▼──────────────┐┌─────────────▼──────────────┐
│       Cron Scheduler        ││        Worker Reaper       │
│  (Croniter Ticker @ 3s)     ││  (Heartbeat Watchdog @ 5s) │
└──────────────┬──────────────┘└─────────────┬──────────────┘
               │                             │
┌──────────────▼─────────────────────────────▼──────────────┐
│             Relational Database Storage (WAL)             │
│   [Queues] [Jobs] [JobExecutions] [DLQ] [Workers] [Logs]  │
└─────────────────────────────▲─────────────────────────────┘
                              │
               Atomic Claims (`BEGIN IMMEDIATE`)
                              │
   ┌──────────────────────────┼──────────────────────────┐
   ▼                          ▼                          ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│ Worker Node #01  │  │ Worker Node #02  │  │ Worker Node #N   │
│ (Poll, Claim,    │  │ (Poll, Claim,    │  │ (Poll, Claim,    │
│  Exec, Heartbeat)│  │  Exec, Heartbeat)│  │  Exec, Heartbeat)│
└──────────────────┘  └──────────────────┘  └──────────────────┘
```

---

## Quickstart & Local Setup

### 1. Requirements
- Python 3.10+
- Dependencies: `Flask`, `flask-cors`, `croniter`, `pytest`, `reportlab`

### 2. Launch the Application
```bash
python run_server.py
```
Open your browser at:
```
http://localhost:5000
```

### 3. Run Automated Tests
```bash
python -m pytest tests/test_scheduler.py -v
```

### 4. Generate Official Architecture & Design PDF Report
```bash
python generate_pdf_report.py
```
This generates `PulseQueue_Architecture_And_Engineering_Report.pdf`.

---

## System Health Score Formula

The console calculates an empirical System Health Score (0–100) based on 4 verified telemetry signals:

$$\text{Health Score} = \text{Worker Liveness (30 pts)} + \text{Backlog Stability (25 pts)} + \text{Reliability (25 pts)} + \text{DLQ Cleanliness (20 pts)}$$

- **Worker Liveness**: $\frac{\text{Active Workers}}{\text{Total Workers}} \times 30$ (Heartbeats $\le 15\text{s}$)
- **Backlog Stability**: $\max\left(0, 25 - \frac{\text{Queued Jobs}}{50} \times 12.5\right)$
- **Reliability**: $\max\left(0, 25 - \text{Failure Rate \%} \times 0.5\right)$
- **DLQ Cleanliness**: $\max\left(0, 20 - \text{Unresolved DLQ Items} \times 2.5\right)$
