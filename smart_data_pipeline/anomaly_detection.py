from sklearn.ensemble import IsolationForest

def detect_anomalies(df):
    model = IsolationForest(contamination=0.05, random_state=42)

    model.fit(df)

    df["anomaly"] = model.predict(df)

    return df





#1 = normal
#-1 = anomaly
