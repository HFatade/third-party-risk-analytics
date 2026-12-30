"""Generate synthetic vendors, score inherent and residual risk, save results."""
import csv, random, sqlite3

WEIGHTS = {"data_sensitivity": .30, "business_criticality": .30,
           "system_access": .25, "regulatory_exposure": .15}

def tier(score):
    if score >= 55: return "Critical"
    if score >= 42: return "High"
    if score >= 28: return "Moderate"
    return "Low"

def score(v):
    # Factors are rated 1-5, so the weighted sum x 20 gives 20-100
    inherent = 20 * sum(v[k] * w for k, w in WEIGHTS.items())
    # Strong controls remove up to 60% of risk; each incident adds 5 points
    residual = inherent * (1 - .6 * v["control_score"] / 100) + 5 * v["incidents_12m"]
    return round(inherent, 1), round(min(residual, 100), 1)

def main():
    random.seed(42)
    cats = ["Cloud Hosting", "Payroll", "Payments", "Marketing", "IT Services", "Facilities"]
    rows = []
    for i in range(1, 201):
        v = {"vendor_id": f"V{i:03}", "category": random.choice(cats)}
        v.update({k: random.randint(1, 5) for k in WEIGHTS})
        v["control_score"] = random.randint(30, 95)
        v["incidents_12m"] = random.choices([0, 1, 2, 3], [75, 17, 6, 2])[0]
        v["inherent_score"], v["residual_score"] = score(v)
        v["inherent_tier"] = tier(v["inherent_score"])
        v["residual_tier"] = tier(v["residual_score"])
        rows.append(v)
    with open("data/vendor_scores.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0]); w.writeheader(); w.writerows(rows)

    db = sqlite3.connect(":memory:")
    db.execute(f"CREATE TABLE vendor_scores ({','.join(rows[0])})")
    db.executemany(f"INSERT INTO vendor_scores VALUES ({','.join('?'*len(rows[0]))})",
                   [list(r.values()) for r in rows])
    for q in open("sql/analysis.sql").read().split(";"):
        if q.strip():
            print(q.strip().splitlines()[0])
            for r in db.execute(q): print("  ", r)

if __name__ == "__main__":
    main()
