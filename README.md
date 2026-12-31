# Advanced Programming Techniques

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.

## Project description

These Python simulations compare two ways to process the same input. For example, the rack monitor sends a notification whenever an alarm starts. Filtering brief temperature spikes cuts repeat alerts, but it also delays the first warning.

## Projects

| No. | Project | Pattern | Simulation result | File or preview |
| --- | --- | --- | --- | --- |
| 01 | [Rack temperature alerts](01-Rack-Alerts/) | Observer | 11 alerts fell to 2, with a 2 s delay per incident. | [run.py](01-Rack-Alerts/02_Simulation/run.py) |
| 02 | [Wafer dispatch on one tool](02-Wafer-Dispatch/) | Strategy | Total lateness fell from 68 to 22 min for nine lots. | [run.py](02-Wafer-Dispatch/02_Simulation/run.py) |
| 03 | [Industrial sensor gateway](03-Sensor-Adapters/) | Adapter | The gateway accepted all 60 valid readings and rejected 20 faulty packets. | [Replay](03-Sensor-Adapters/replay.gif) |
| 04 | [Alarm lifecycle simulator](04-Alarm-Lifecycle/) | State | 5 incident starts · baseline missed 2 recurrences |

## Basic usage

Each folder contains a replay and a dashboard. The first two scripts show how the scenarios run. They depend on private Python modules. The sensor gateway source is private.

The examples use synthetic data. Different arrival times, sensor noise or message delays can change the results.

## Use of AI

AI tools assisted with development and documentation.
