from data_ingestion import fetch_data
from data_cleaning import clean_data
from anomaly_detection import detect_anomalies

def run_pipeline():
    print("Fetching data...")
    df = fetch_data()

    print("Cleaning data...")
    df = clean_data(df)

    print("Detecting anomalies...")
    df = detect_anomalies(df)

    df.to_csv("processed_data.csv", index=False)

    print("Pipeline completed. Data saved!")

if __name__ == "__main__":
    run_pipeline()
