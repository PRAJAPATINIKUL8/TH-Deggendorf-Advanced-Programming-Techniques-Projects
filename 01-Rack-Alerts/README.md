# Rack temperature alerts

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.

## Project description

The rack monitor receives one temperature reading per second. A brief spike can trigger an alert, and a missing reading can interrupt one. I used the Observer pattern to compare immediate and filtered alerts on the same two 90-second traces.

## Data and results

Both traces contain two sustained heat events. The stress case adds brief spikes, dips and missing readings. Filtering reduced the alert count from 11 to 2. It also delayed the first alert for each event by two seconds.

| Scenario | Instant alerts | Filtered alerts | Incidents detected by each |
|---|---:|---:|---:|
| Normal | 2 | 2 | 2 of 2 |
| Stress | 11 | 2 | 2 of 2 |

![Animated comparison of the stress scenario](replay.gif)

The shaded gaps in the replay mark missing readings. The strips below the temperature trace show when each alarm was active. Short heat events could be missed. The thresholds are illustrative.

## Main project file

[run.py](02_Simulation/run.py) defines the scenarios and exports the results. It imports the private module `alerts.py`, so the public script cannot run on its own. [View the final dashboard](dashboard.png).

## Use of AI

AI assisted with the simulation, tests and documentation.
