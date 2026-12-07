# Power BI Dashboard – Handwritten Digit Recognition

The CSV is generated at `data/digits.csv`. Import it in Power BI Desktop using **Home → Get data → Text/CSV**.

Each row represents one 8x8 grayscale digit image. `label` is the digit (0–9), and `pixel_0` through `pixel_63` are pixel intensities from 0 to 16.

## Suggested visuals
- KPI card: Total Images
- KPI card: Distinct Digits
- Column chart: Image count by `label`
- Bar chart: Average pixel intensity by `label`
- Table: Digit label, image count, average intensity
- Slicer: `label`

## DAX measures
Replace `'digits'` with the actual imported table name if needed.

```DAX
Total Images = COUNTROWS('digits')

Distinct Digits = DISTINCTCOUNT('digits'[label])

Average Pixel Intensity =
AVERAGEX(
    'digits',
    DIVIDE(
        'digits'[pixel_0] + 'digits'[pixel_1] + 'digits'[pixel_2] +
        'digits'[pixel_3] + 'digits'[pixel_4] + 'digits'[pixel_5] +
        'digits'[pixel_6] + 'digits'[pixel_7] + 'digits'[pixel_8] +
        'digits'[pixel_9] + 'digits'[pixel_10] + 'digits'[pixel_11] +
        'digits'[pixel_12] + 'digits'[pixel_13] + 'digits'[pixel_14] +
        'digits'[pixel_15] + 'digits'[pixel_16] + 'digits'[pixel_17] +
        'digits'[pixel_18] + 'digits'[pixel_19] + 'digits'[pixel_20] +
        'digits'[pixel_21] + 'digits'[pixel_22] + 'digits'[pixel_23] +
        'digits'[pixel_24] + 'digits'[pixel_25] + 'digits'[pixel_26] +
        'digits'[pixel_27] + 'digits'[pixel_28] + 'digits'[pixel_29] +
        'digits'[pixel_30] + 'digits'[pixel_31] + 'digits'[pixel_32] +
        'digits'[pixel_33] + 'digits'[pixel_34] + 'digits'[pixel_35] +
        'digits'[pixel_36] + 'digits'[pixel_37] + 'digits'[pixel_38] +
        'digits'[pixel_39] + 'digits'[pixel_40] + 'digits'[pixel_41] +
        'digits'[pixel_42] + 'digits'[pixel_43] + 'digits'[pixel_44] +
        'digits'[pixel_45] + 'digits'[pixel_46] + 'digits'[pixel_47] +
        'digits'[pixel_48] + 'digits'[pixel_49] + 'digits'[pixel_50] +
        'digits'[pixel_51] + 'digits'[pixel_52] + 'digits'[pixel_53] +
        'digits'[pixel_54] + 'digits'[pixel_55] + 'digits'[pixel_56] +
        'digits'[pixel_57] + 'digits'[pixel_58] + 'digits'[pixel_59] +
        'digits'[pixel_60] + 'digits'[pixel_61] + 'digits'[pixel_62] +
        'digits'[pixel_63],
        64
    )
)
```

## Questions to answer
- Which digit has the most samples?
- Are all ten classes similarly represented?
- How does average pixel intensity differ by digit?

Save the Power BI report as `powerbi/handwritten_digit_dashboard.pbix`.
