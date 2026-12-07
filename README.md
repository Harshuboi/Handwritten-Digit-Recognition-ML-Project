# Handwritten Digit Recognition using Machine Learning

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Machine Learning](https://img.shields.io/badge/ML-Scikit--learn-orange)
![Status](https://img.shields.io/badge/Status-Ready-success)

## Project Overview
A machine learning project that classifies handwritten digits from 0 to 9 using a Random Forest classifier. It uses Scikit-learn's built-in handwritten digits dataset: 1,797 grayscale images represented as 8x8 pixel matrices.

## Dataset
- 1,797 samples
- 10 classes (digits 0–9)
- 64 features per image (8x8 pixels)
- Pixel intensity range: 0–16

## Technologies
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Joblib, Power BI.

## Project Structure
```text
Handwritten-Digit-Recognition/
├── data/digits.csv
├── src/
│   ├── data_analysis.py
│   ├── visualization.py
│   ├── train_model.py
│   └── predict.py
├── models/
├── outputs/
├── powerbi/handwritten_digit_dashboard_guide.md
├── requirements.txt
└── README.md
```

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```
Windows activation: `.venv\Scripts\activate`

## Run (from project root)
```bash
python src/data_analysis.py
python src/visualization.py
python src/train_model.py
python src/predict.py
```

When prompted, enter a row index from 0 to 1796. The script displays that sample image and prints its actual digit, predicted digit, and class probabilities.

## ML Workflow
1. Load and export the built-in digits dataset.
2. Explore data using Pandas.
3. Visualize class distribution and average digit images.
4. Split data into 80% training and 20% testing.
5. Train a Random Forest classifier.
6. Evaluate with accuracy, precision, recall, F1-score, and confusion matrix.
7. Save the model using Joblib.

## Power BI
See `powerbi/handwritten_digit_dashboard_guide.md` for import instructions, report ideas, and DAX measures. Create the `.pbix` report in Power BI Desktop.

## Important Note
This project uses Scikit-learn's 8x8 digits dataset, not the larger 28x28 MNIST dataset. The prediction script predicts a selected row from the dataset; it does not yet accept a photo or a drawing from a camera.

## Author
Harsh Mishra
