# 01 · Rack temperature alerts

**Observer pattern** · Python · Synthetic simulation

How many notifications does a technician receive when a temperature sensor briefly spikes or drops out?

**[View the main Python file (run.py)](02_Simulation/run.py)** · The script runs both scenarios and exports the results. Running it requires the private `alerts.py` module.

![Animated comparison of the stress scenario](replay.gif)

## What changed

With noise and dropouts, the alert count fell from 11 to 2. Both sustained incidents were detected, each two seconds later. Five baseline alerts started outside an incident. The other four extra alerts were repeat notifications during heat events.

| Scenario | Instant alerts | Filtered alerts | Incidents detected by each |
|---|---:|---:|---:|
| Normal | 2 | 2 | 2 of 2 |
| Stress | 11 | 2 | 2 of 2 |

The shaded gaps show missing readings. The two strips indicate when each alarm was active.

[Open the final dashboard](dashboard.png)

## Limits

These are two constructed 90-second traces. Short real incidents could go undetected. The thresholds are illustrative and unsuitable for selecting real equipment limits.

Independent portfolio study. The simulation, tests and documentation were developed with AI assistance.

---

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.
