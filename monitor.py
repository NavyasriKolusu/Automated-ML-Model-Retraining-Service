from sklearn.metrics import accuracy_score
from model_store import load_model
from data_utils import load_dataset

PERFORMANCE_THRESHOLD = 0.90

def evaluate_model():
    model = load_model()
    _, X_test, _, y_test = load_dataset()
    preds = model.predict(X_test)
    score = accuracy_score(y_test, preds)
    return score, PERFORMANCE_THRESHOLD, score < PERFORMANCE_THRESHOLD
