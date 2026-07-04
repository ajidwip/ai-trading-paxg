import tensorflow as tf
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Input
from tensorflow.keras.layers import LSTM
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Dropout


def build_model(input_shape):

    model = Sequential([

        Input(shape=input_shape),

        LSTM(
            64,
            return_sequences=True
        ),

        Dropout(0.2),

        LSTM(
            32
        ),

        Dropout(0.2),

        Dense(
            32,
            activation="relu"
        ),

        Dense(
            3,
            activation="softmax"
        )

    ])

    model.compile(

        optimizer="adam",

        loss="sparse_categorical_crossentropy",

        metrics=["accuracy"]

    )

    return model