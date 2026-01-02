from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score
from data_utils import load_dataset
from model_store import save_model


def retrain_model():
    """Retrain the model with standard scaling and a logistic regression classifier.

    Using a pipeline with scaling and a higher max_iter helps avoid convergence
    warnings and improves stability for different datasets/environments.
    """
    X_train, X_test, y_train, y_test = load_dataset()

    model = Pipeline([
        ("scaler", StandardScaler()),
        (
            "clf",
            LogisticRegression(max_iter=2000, solver="lbfgs", random_state=42),
        ),
    ])

    model.fit(X_train, y_train)
    score = accuracy_score(y_test, model.predict(X_test))
    save_model(model)
    return score
