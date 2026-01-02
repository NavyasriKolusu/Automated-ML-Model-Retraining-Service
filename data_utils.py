from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

def load_dataset():
    data = load_breast_cancer()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.25, random_state=42
    )
    return X_train, X_test, y_train, y_test
