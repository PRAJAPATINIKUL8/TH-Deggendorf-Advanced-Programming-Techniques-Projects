# 03 · Industrial sensor gateway

**Adapter pattern** · Synthetic coolant loop

A cooling operator needs temperature and pressure readings in consistent units. How many usable readings reach the operator when instruments report in different units and some messages arrive late?

![Cumulative results for 80 synthetic packets](replay.gif)

## Measured results

The gateway delivered **60 correct readings** in the stress run. The baseline accepted 16 more packets, but all 16 were invalid. It also reported the wrong value for 20 valid readings.

| Run | Approach | Accepted | Correct | Conversion errors | Invalid accepted |
|---|---|---:|---:|---:|---:|
| Clean · 60 packets | Baseline | 60 | 40 | 20 | 0 |
| Clean · 60 packets | Gateway | 60 | 60 | 0 | 0 |
| Stress · 80 packets | Baseline | 76 | 40 | 20 | 16 |
| Stress · 80 packets | Gateway | 60 | 60 | 0 | 0 |

Accepted counts include all three categories to their right. Both runs contain the same 60 valid readings. The stress run adds 10 stale packets and 10 other faults.

[View the final dashboard](dashboard.png)

## Trade-off and limits

Stricter screening can leave gaps when good measurements arrive late. Both runs assume synchronized clocks. A different delay distribution or unit mix would change the counts. This study measures data quality in a scripted simulation. It provides no evidence about live equipment or processing speed.

Independent portfolio study developed with AI assistance.

---

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.
