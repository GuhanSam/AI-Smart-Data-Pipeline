import pandas as pd
import numpy as np

def fetch_data():
    # Simulate sensor data
    data = {
        "temperature": np.random.normal(25, 5, 100),
        "humidity": np.random.normal(60, 10, 100),
    }

    df = pd.DataFrame(data)

    # Insert anomalies
    df.loc[5] = [100, 5]
    df.loc[50] = [-10, 200]

    return df
