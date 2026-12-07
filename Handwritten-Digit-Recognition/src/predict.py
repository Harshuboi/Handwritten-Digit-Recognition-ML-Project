from pathlib import Path
import joblib
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "digits.csv"
MODEL = ROOT / "models" / "digit_model.pkl"

def main():
    if not DATA.exists() or not MODEL.exists():
        raise FileNotFoundError("Run data_analysis.py and train_model.py first")
    df = pd.read_csv(DATA)
    model = joblib.load(MODEL)
    features = [f"pixel_{i}" for i in range(64)]

    try:
        index = int(input(f"Choose sample row (0-{len(df)-1}): "))
        if not 0 <= index < len(df):
            raise ValueError(f"Enter an index from 0 to {len(df)-1}.")
        sample = df.loc[[index], features]
        actual = int(df.loc[index, "label"])
        prediction = int(model.predict(sample)[0])
        probabilities = model.predict_proba(sample)[0]

        plt.imshow(sample.to_numpy().reshape(8, 8), cmap="gray_r", vmin=0, vmax=16)
        plt.title(f"Actual: {actual} | Predicted: {prediction}")
        plt.axis("off")
        plt.show()

        print("Actual digit:", actual)
        print("Predicted digit:", prediction)
        print("\nClass probabilities:")
        for digit, probability in zip(model.classes_, probabilities):
            print(f"{digit}: {probability:.2%}")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
