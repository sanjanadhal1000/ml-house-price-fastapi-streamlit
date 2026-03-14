import pandas as pd

def load_data(path):
    df = pd.read_csv(path)

    # Drop ID column
    df = df.drop(columns=["Property_ID"])

    return df


def split_features_target(df):

    X = df.drop("Price", axis=1)
    y = df["Price"]

    return X, y