from pathlib import Path
import pandas as pd
from sklearn.datasets import load_digits

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "digits.csv"

def main():
    digits = load_digits()
    columns = [f"pixel_{i}" for i in range(64)]
    df = pd.DataFrame(digits.data, columns=columns)
    df["label"] = digits.target.astype(int)
    df.to_csv(OUT, index=False)
    print("Saved:", OUT)
    print("\nFirst five rows:\n", df.head())
    print("\nShape:", df.shape)
    print("\nMissing values:", df.isnull().sum().sum())
    print("\nDigit counts:\n", df["label"].value_counts().sort_index())
    print("\nSummary:\n", df.describe())

if __name__ == "__main__":
    main()
