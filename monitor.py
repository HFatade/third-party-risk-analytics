"""Simulate 12 months of vendor monitoring and report key risk indicators (KRIs)."""
import csv, random, sqlite3

# KRI: (label, escalation threshold in percent of vendors)
KRIS = {"overdue": ("Overdue assessments", 5), "soc2_expired": ("Expired SOC 2 reports", 4),
        "sla_breach": ("SLA breaches", 5), "open_findings": ("Vendors with open findings", 8)}
CYCLE = {"Critical": 12, "High": 12, "Moderate": 24, "Low": 36}  # months between reviews

def simulate(vendors):
    random.seed(7)
    rows = []
    for v in vendors:
        due, soc2 = random.randint(-2, 24), random.randint(0, 20)  # month index when due
        findings = 0
        weak = 1 - int(v["control_score"]) / 100
        for m in range(1, 13):
            if m > due and random.random() < .35: due = m + CYCLE[v["residual_tier"]]
            if m > soc2 and random.random() < .45: soc2 = m + 12
            if random.random() < .08 * weak: findings += 1
            if findings and random.random() < .2: findings -= 1
            rows.append({"month": f"2026-{m:02}", "vendor_id": v["vendor_id"],
                "category": v["category"], "tier": v["residual_tier"],
                "overdue": int(m > due), "soc2_expired": int(m > soc2),
                "sla_breach": int(random.random() < .12 * weak),
                "open_findings": int(findings > 0)})
    return rows

def save(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0]); w.writeheader(); w.writerows(rows)

def main():
    rows = simulate(list(csv.DictReader(open("data/vendor_scores.csv"))))
    db = sqlite3.connect(":memory:")
    db.execute(f"CREATE TABLE m ({','.join(rows[0])})")
    db.executemany(f"INSERT INTO m VALUES ({','.join('?'*len(rows[0]))})",
                   [list(r.values()) for r in rows])
    summary = []
    for col, (label, limit) in KRIS.items():
        for month, pct in db.execute(f"SELECT month, ROUND(100.0*AVG({col}),1) FROM m GROUP BY month"):
            summary.append({"month": month, "kri": label, "percent": pct,
                            "threshold": limit, "status": "ESCALATE" if pct > limit else "OK"})
    save("data/vendor_monthly.csv", rows)
    save("data/kri_summary.csv", summary)
    for label, _ in KRIS.values():
        s = [x for x in summary if x["kri"] == label]
        print(f"| {label} | {s[0]['percent']}% | {s[-1]['percent']}% | {s[-1]['threshold']}% | "
              f"{sum(x['status']=='ESCALATE' for x in s)} |")

if __name__ == "__main__":
    main()
