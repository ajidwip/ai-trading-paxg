import numpy as np

from app.ai.dataset_loader import load_data
from app.ai.lstm_model import build_model


print("=" * 50)
print("LOADING DATASET")
print("=" * 50)

X_train, X_test, y_train, y_test = load_data()

print(f"Train : {X_train.shape}")
print(f"Test  : {X_test.shape}")

print()

print("=" * 50)
print("BUILD MODEL")
print("=" * 50)

model = build_model(

    input_shape=(

        X_train.shape[1],

        X_train.shape[2]

    )

)

model.summary()

print()

print("=" * 50)
print("TRAINING")
print("=" * 50)

history = model.fit(

    X_train,

    y_train,

    validation_data=(

        X_test,

        y_test

    ),

    epochs=10,

    batch_size=32,

    shuffle=True,

    verbose=1

)

model.save(

    "data/lstm_model.h5"

)

print()

print("=" * 50)
print("MODEL SAVED")
print("=" * 50)