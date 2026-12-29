# Wafer dispatch on one tool

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.

## Project description

One machine processes wafer lots one at a time. The Python simulation uses the Strategy pattern to switch between two rules for choosing the next waiting lot. One takes the earliest arrival. The other takes the earliest deadline.

## Results

Each synthetic lot has a release time, processing time and deadline. In the nine-lot run, changing the order reduced total tardiness from 68 to 22 minutes. Both schedules finished at minute 47, and the longest wait increased from 22 to 24 minutes.

| Scenario | Policy | Late lots | Total tardiness | Last finish |
|---|---|---:|---:|---:|
| Six lots | Arrival | 3 | 21 min | 32 min |
| Six lots | Deadline | 0 | 0 min | 32 min |
| Nine lots | Arrival | 6 | 68 min | 47 min |
| Nine lots | Deadline | 4 | 22 min | 47 min |

![Animated comparison of the stress scenario](replay.gif)

Total tardiness adds the minutes each lot finishes late. It can exceed the duration of a shift. Orange blocks in the replay mark late lots. The simulation excludes setup time and breakdowns, and each lot runs to completion.

## Main project file

[run.py](02_Simulation/run.py) defines the scenarios and exports the results. It imports the private module `dispatch.py`, so the public script cannot run on its own. [View the final dashboard](dashboard.png).

## Use of AI

AI assisted with the simulation, tests and documentation.
