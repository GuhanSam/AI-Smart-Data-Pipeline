def clean_data(df):
    df = df.dropna()

    # Limit realistic values
    df["temperature"] = df["temperature"].clip(-20, 60)
    df["humidity"] = df["humidity"].clip(0, 100)

    return df
