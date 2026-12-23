"""Reproduce every figure quoted in the case study. Run: python src/key_metrics.py"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"
df = pd.concat([pd.read_csv(DATA / f"airline_{s}.csv") for s in ("train", "test")], ignore_index=True)
df["sat"] = df["satisfaction"].eq("satisfied")


def rate(frame, by):
    """Share satisfied (%) and response count per group."""
    out = frame.groupby(by, observed=True)["sat"].agg(["mean", "size"])
    out["mean"] = (out["mean"] * 100).round(1)
    return out.rename(columns={"mean": "satisfied_%", "size": "responses"})


print(f"Responses: {len(df):,}  Distinct IDs: {df['id'].nunique():,}")
print(f"Satisfied: {df['sat'].sum():,} ({df['sat'].mean():.1%})")

for label, part in [("All trips", df)] + list(df.groupby("Type of Travel")):
    t = rate(part, "Class")
    means = part.groupby("Class")["sat"].mean() * 100
    print(f"\n{label}: Business minus Economy = {means['Business'] - means['Eco']:.1f} pp\n{t}")

share = df.groupby("Class")["Type of Travel"].apply(lambda s: s.eq("Business travel").mean() * 100)
print(f"\nBusiness-trip share by cabin (%):\n{share.round(1)}")

delay = df["Arrival Delay in Minutes"]
bands = pd.cut(delay, [-1, 0, 15, 30, 60, 120, float("inf")],
               labels=["0", "1-15", "16-30", "31-60", "61-120", "121+"])
print(f"\nMissing arrival delays: {delay.isna().sum()}\n{rate(df.assign(band=bands), 'band')}")
q1, q3 = delay.quantile([0.25, 0.75])
upper = q3 + 1.5 * (q3 - q1)
print(f"Outlier threshold: {upper} min, above it: {(delay > upper).sum():,}, 500+ min: {(delay >= 500).sum()}")

for col in ["Online boarding", "Seat comfort", "Cleanliness", "Inflight entertainment"]:
    rated = df[df[col] > 0]
    group = pd.cut(rated[col], [0, 2, 3, 5], labels=["1-2", "3", "4-5"])
    print(f"\n{col}\n{rate(rated.assign(rating=group), 'rating')}")
