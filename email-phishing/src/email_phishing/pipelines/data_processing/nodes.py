import pandas as pd


def preprocess_emails(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna(subset=["label"])
    df = df.fillna(df.median(numeric_only=True))
    df = df[(df >= 0).all(axis=1)]
    df = df.drop_duplicates().reset_index(drop=True)
    return df
