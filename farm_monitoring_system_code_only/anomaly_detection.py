from sklearn.ensemble import IsolationForest
import numpy as np

movement_data = np.array([[10, 20], [15, 25], [50, 60], [5, 10]])
model = IsolationForest(n_estimators=100, contamination=0.1)
model.fit(movement_data)

new_data = np.array([[50, 60]])
anomaly = model.predict(new_data)

if anomaly == -1:
    print("Anomaly detected!")