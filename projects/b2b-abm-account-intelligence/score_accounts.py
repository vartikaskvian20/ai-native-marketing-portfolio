import pandas as pd

WEIGHTS = {"segment_fit": 0.50, "company_scale": 0.30, "engagement_signal": 0.20}


def main():
    df = pd.read_csv("accounts.csv")
    for column in WEIGHTS:
        if column not in df or not df[column].between(1, 5).all():
            raise ValueError(f"{column} must exist and contain values from 1 to 5")
    df["score"] = sum(df[col] * weight for col, weight in WEIGHTS.items())
    df["tier"] = df["score"].apply(
        lambda x: "Tier 1" if x >= 4.2 else ("Tier 2" if x >= 3.2 else "Tier 3")
    )
    df["rationale"] = df.apply(
        lambda r: f"Fit {r.segment_fit}/5; scale {r.company_scale}/5; "
                  f"engagement proxy {r.engagement_signal}/5", axis=1
    )
    df.sort_values("score", ascending=False).to_csv("prioritised_accounts.csv", index=False)
    print("Created prioritised_accounts.csv")


if __name__ == "__main__":
    main()
