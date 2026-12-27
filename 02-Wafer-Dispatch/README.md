# 02 · Wafer dispatch on one tool

**Strategy pattern** · Python · Synthetic simulation

When several wafer lots wait for one machine, does changing their order help the line meet deadlines?

**[View the main Python file (run.py)](02_Simulation/run.py)** · The script runs both scenarios and exports the results. Running it requires the private `dispatch.py` module.

![Animated comparison of the stress scenario](replay.gif)

## What changed

In the nine-lot run, total tardiness fell from 68 to 22 minutes. Both schedules finished at minute 47. The longest wait increased from 22 to 24 minutes.

| Scenario | Policy | Late lots | Total tardiness | Last finish |
|---|---|---:|---:|---:|
| Six lots | Arrival | 3 | 21 min | 32 min |
| Six lots | Deadline | 0 | 0 min | 32 min |
| Nine lots | Arrival | 6 | 68 min | 47 min |
| Nine lots | Deadline | 4 | 22 min | 47 min |

Each block represents one lot. Orange indicates a late completion. Total tardiness adds the delay of each late lot, so it can exceed the length of the shift.

[Open the final dashboard](dashboard.png)

## Limits

One simulated machine processes each lot to completion. The model omits setup changes and downtime. Different arrival patterns can reverse the result.

Independent portfolio study. The simulation, tests and documentation were developed with AI assistance.

---

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.
