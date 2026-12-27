# Nikul Prajapati , M.Sc. Electrical Engineering and Information Technology (Automation), TH Deggendorf.
from pathlib import Path
import sys
import csv

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "01_Source"))
from dispatch import Lot, arrival, deadline, schedule


def scenario(stress):
    base = [Lot("A", 0, 6, 8), Lot("B", 1, 10, 31), Lot("C", 2, 4, 11),
            Lot("D", 8, 3, 15), Lot("E", 12, 6, 34), Lot("F", 18, 3, 28)]
    if stress:
        base.extend([Lot("G", 4, 5, 16), Lot("H", 12, 4, 23), Lot("I", 24, 6, 38)])
    return base


def run(stress):
    case = "stress" if stress else "normal"
    with (ROOT / "04_Results" / f"{case}.csv").open("w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow("policy,lot,release,start,end,due,tardy_min".split(","))
        for rule in (arrival, deadline):
            slots = schedule(scenario(stress), rule)
            for s in slots:
                writer.writerow([rule.__name__, s.lot.name, s.lot.release, s.start,
                                 s.end, s.lot.due, s.tardiness])
            print(case, rule.__name__, "late lots", sum(s.tardiness > 0 for s in slots),
                  "total tardiness (min)", sum(s.tardiness for s in slots),
                  "finish (min)", slots[-1].end,
                  "max wait (min)", max(s.start-s.lot.release for s in slots))


if __name__ == "__main__":
    run(False)
    run(True)
