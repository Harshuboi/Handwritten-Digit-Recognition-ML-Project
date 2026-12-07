from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "digits.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def main():
    if not DATA.exists():
        raise FileNotFoundError("Run python src/data_analysis.py first")
    df = pd.read_csv(DATA)
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(8, 4))
    sns.countplot(data=df, x="label")
    plt.title("Distribution of Handwritten Digits")
    plt.xlabel("Digit")
    plt.ylabel("Number of Images")
    plt.tight_layout()
    plt.savefig(OUT / "digit_distribution.png")
    plt.close()

    pixels = [f"pixel_{i}" for i in range(64)]
    fig, axes = plt.subplots(2, 5, figsize=(10, 5))
    for digit, ax in enumerate(axes.flat):
        avg = df.loc[df.label == digit, pixels].mean().to_numpy().reshape(8, 8)
        ax.imshow(avg, cmap="gray_r", vmin=0, vmax=16)
        ax.set_title(f"Digit {digit}")
        ax.axis("off")
    fig.suptitle("Average Handwritten Image by Digit")
    plt.tight_layout()
    plt.savefig(OUT / "average_digit_images.png")
    plt.close()

    plt.figure(figsize=(9, 7))
    sns.heatmap(df[pixels].corr(), cmap="coolwarm", center=0,
                xticklabels=False, yticklabels=False)
    plt.title("Pixel Feature Correlation")
    plt.tight_layout()
    plt.savefig(OUT / "pixel_correlation_heatmap.png")
    plt.close()
    print("Charts saved in:", OUT)

if __name__ == "__main__":
    main()
