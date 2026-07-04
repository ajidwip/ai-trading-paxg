import os
import joblib
import numpy as np
import tensorflow as tf


class AIPredictor:

    def __init__(self, model_path="data/lstm_model.h5"):

        self.model = tf.keras.models.load_model(model_path)

        if not os.path.exists("data/scaler.pkl"):
            raise FileNotFoundError(
                "scaler.pkl belum ada. Jalankan training terlebih dahulu."
            )

        self.scaler = joblib.load("data/scaler.pkl")

        # Buffer 15 candle terakhir
        self.sequence_length = 15
        self.sequence_buffer = []

    def warmup(self, features):

        """
        Mengisi buffer sequence saat startup.
        Tidak melakukan prediksi.
        """

        self.sequence_buffer.append(features)

        if len(self.sequence_buffer) > self.sequence_length:
            self.sequence_buffer.pop(0)

    def predict(self, feature):

        self.sequence_buffer.append(feature)

        if len(self.sequence_buffer) > self.sequence_length:
            self.sequence_buffer.pop(0)

        if len(self.sequence_buffer) < self.sequence_length:
            return 1, np.array([0.0, 1.0, 0.0])

        sequence = np.array(self.sequence_buffer, dtype=np.float32)

        sequence = self.scaler.transform(sequence)

        sequence = sequence.reshape(
            1,
            self.sequence_length,
            sequence.shape[1]
        )

        pred = self.model.predict(sequence, verbose=0)[0]

        action = np.argmax(pred)

        return action, pred