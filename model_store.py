import joblib
import os
from sklearn.linear_model import LogisticRegression

MODEL_PATH = "model.bin"

def initialize_model():
    if not os.path.exists(MODEL_PATH):
        model = LogisticRegression()
        joblib.dump(model, MODEL_PATH)

def load_model():
    return joblib.load(MODEL_PATH)

def save_model(model):
    joblib.dump(model, MODEL_PATH)
