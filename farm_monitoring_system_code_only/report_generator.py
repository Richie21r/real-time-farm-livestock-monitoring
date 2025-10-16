import pandas as pd

data = {
    "Animal ID": [1, 2, 3],
    "Activity": ["Grazing", "Resting", "Walking"],
    "Anomaly": [False, True, False],
    "Disease Detected": [False, False, True]
}

df = pd.DataFrame(data)
df.to_csv("daily_report.csv", index=False)