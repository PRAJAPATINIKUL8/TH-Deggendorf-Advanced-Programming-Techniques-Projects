# Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "01_Source"))
from alerts import Sample, replay


def scenario(stress):
    for t in range(90):
        incident = 22 <= t < 37 or 61 <= t < 78
        value = (32 if incident else 26) + ((7*t) % 9 - 4) / 5
        if stress:
            if t in (6, 12, 13, 46, 52, 83):
                value = 31.3
            if t in (29, 31, 65, 69):
                value = 29.6
            if t in (32, 33, 54, 55, 56):
                value = None
        yield Sample(t, value, incident)


def run(stress):
    samples = list(scenario(stress))
    trace, events = replay(samples)
    prefix = "stress" if stress else "normal"
    for name, header, rows in [
        ("trace", "s,C,incident,instant,filtered,fault", trace),
        ("events", "s,policy,event", events)
    ]:
        with (ROOT / "04_Results" / f"{prefix}_{name}.csv").open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header.split(","))
            writer.writerows(rows)
    starts = [s.second for s in samples if s.incident and
              (s.second == 0 or not samples[s.second - 1].incident)]
    for policy in ("instant", "filtered"):
        alerts = [t for t, p, k in events if p == policy and k == "ALERT"]
        delays = []
        for start in starts:
            end = next((s.second for s in samples[start:] if not s.incident), len(samples))
            delays.append(next((t-start for t in alerts if start <= t < end), None))
        print(prefix, policy, "alerts", len(alerts), "outside incidents",
              sum(not samples[t].incident for t in alerts), "onset delays (s)", delays)
    return trace, events


if __name__ == "__main__":
    run(False)
    run(True)
