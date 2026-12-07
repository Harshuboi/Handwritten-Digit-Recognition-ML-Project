from pathlib import Path
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "digits.csv"
MODEL_DIR = ROOT / "models"
OUT = ROOT / "outputs"
MODEL_DIR.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)

def main():
    if not DATA.exists():
        raise FileNotFoundError("Run python src/data_analysis.py first")
    df = pd.read_csv(DATA)
    features = [f"pixel_{i}" for i in range(64)]
    X, y = df[features], df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    model = RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    print(f"Test accuracy: {accuracy_score(y_test, pred):.2%}")
    print("\nClassification report:\n",
          classification_report(y_test, pred, zero_division=0))
    cm = confusion_matrix(y_test, pred)
    plt.figure(figsize=(9, 7))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                xticklabels=range(10), yticklabels=range(10))
    plt.xlabel("Predicted digit")
    plt.ylabel("Actual digit")
    plt.title("Handwritten Digit Recognition - Confusion Matrix")
    plt.tight_layout()
    plt.savefig(OUT / "confusion_matrix.png")
    plt.close()

    path = MODEL_DIR / "digit_model.pkl"
    joblib.dump(model, path)
    print("Saved model:", path)

if __name__ == "__main__":
    main()
