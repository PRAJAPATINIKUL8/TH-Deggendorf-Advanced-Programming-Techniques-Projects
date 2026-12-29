# Industrial sensor gateway

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.

## Project description

The simulated coolant loop receives temperature and pressure readings in different units. An adapter converts each instrument’s readings to common units. The gateway also checks for late or invalid messages.

## Data and results

Both runs contain 60 valid readings. The stress run adds 10 stale packets and 10 other faults. The baseline accepted 16 invalid packets and misread 20 valid ones. The gateway reported all 60 valid readings correctly and rejected all 20 faulty packets.

| Run | Approach | Accepted | Correct | Conversion errors | Invalid accepted |
|---|---|---:|---:|---:|---:|
| Clean · 60 packets | Baseline | 60 | 40 | 20 | 0 |
| Clean · 60 packets | Gateway | 60 | 60 | 0 | 0 |
| Stress · 80 packets | Baseline | 76 | 40 | 20 | 16 |
| Stress · 80 packets | Gateway | 60 | 60 | 0 | 0 |

![Cumulative results for 80 synthetic packets](replay.gif)

The three columns after “Accepted” add up to the accepted count. The simulation assumes synchronized clocks. A delayed but otherwise valid reading can leave a gap in the output. The test measures data quality, not processing speed.

## Main project file

The Python source is private. The [dashboard](dashboard.png) shows the final packet counts for both methods.

## Use of AI

AI assisted with the simulation project and documentation.
