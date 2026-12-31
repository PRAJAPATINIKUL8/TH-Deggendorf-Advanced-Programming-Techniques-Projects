# 04 · Alarm lifecycle simulator

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.

## Project description

This offline Python simulation models three alarm types in a virtual operator console. A State-pattern controller records new alarms, acknowledgements, clearances and recurrences. The public folder contains a watermarked dashboard and replay generated from deterministic synthetic inputs.

## Results

In the stress case, the controller identified **5 incident starts**, including **2 recurrences** while an alarm remained physically active. A binary rising-edge baseline detected **3 incidents** and missed the 2 recurrences. The controller rejected **5 invalid operator transitions**.

![Watermarked stress dashboard](dashboard.png)

[Animated event replay](replay.gif)

## Testing and limitations

The dashboard and replay are offline renders from a deterministic simulation. They do not measure a live alarm system, operator performance, safety behavior or field reliability. The source code, tests, raw CSV data and detailed engineering documentation remain private.

## Use of AI

AI tools assisted with the documentation and visual layout.

---

Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.
