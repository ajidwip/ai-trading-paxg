import json
import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler


def load_data(path="data/dataset.csv"):

    df = pd.read_csv(path)

    # ==========================================
    # Parse JSON menjadi list Python
    # ==========================================

    sequences = df["sequence"].apply(json.loads).tolist()

    X = np.asarray(sequences, dtype=np.float32)

    y = df["label"].to_numpy(dtype=np.int32)

    # ==========================================
    # Normalisasi Feature
    # ==========================================

    samples = X.shape[0]
    timesteps = X.shape[1]
    features = X.shape[2]

    scaler = MinMaxScaler()

    X = X.reshape(samples * timesteps, features)

    X = scaler.fit_transform(X)

    X = X.reshape(samples, timesteps, features)

    joblib.dump(
        scaler,
        "data/scaler.pkl"
    )

    return train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        shuffle=True
    )