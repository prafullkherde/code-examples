import math
from typing import List, Tuple, Dict

def _train_test_split(X: List[List[float]], y: List[float], test_size: float = 0.4) -> Tuple[List[List[float]], List[List[float]], List[float], List[float]]:
    if len(X) != len(y):
        raise ValueError("X and y must have the same length")
    split = int(len(X) * (1 - test_size))
    return X[:split], X[split:], y[:split], y[split:]

def _fit_scaler(X: List[List[float]]) -> Tuple[List[float], List[float]]:
    # column‑wise mean and std
    cols = len(X[0])
    means = []
    stds = []
    for c in range(cols):
        col_vals = [row[c] for row in X]
        m = sum(col_vals) / len(col_vals)
        means.append(m)
        var = sum((v - m) ** 2 for v in col_vals) / len(col_vals)
        stds.append(math.sqrt(var) if var > 0 else 1.0)
    return means, stds

def _apply_scaler(X: List[List[float]], mean: List[float], std: List[float]) -> List[List[float]]:
    scaled = []
    for row in X:
        scaled.append([(v - m) / s for v, m, s in zip(row, mean, std)])
    return scaled

def _mae(y_true: List[float], y_pred: List[float]) -> float:
    return sum(abs(a - b) for a, b in zip(y_true, y_pred)) / len(y_true)

def train_and_evaluate(X: List[List[float]], y: List[float]) -> Dict[str, float]:
    """Fit a constant‑mean estimator with proper train‑test split.

    Returns a dictionary with keys:
    * ``mae`` – mean absolute error on the test set
    * ``mean_target`` – the constant prediction value
    * ``feature_means`` – scaling means (for illustration)
    * ``feature_stds`` – scaling stds (for illustration)
    """
    X_train, X_test, y_train, y_test = _train_test_split(X, y)
    mean_feat, std_feat = _fit_scaler(X_train)
    X_train_s = _apply_scaler(X_train, mean_feat, std_feat)
    X_test_s = _apply_scaler(X_test, mean_feat, std_feat)
    # estimator: predict the mean of the training target
    mean_target = sum(y_train) / len(y_train)
    y_pred = [mean_target] * len(y_test)
    mae = _mae(y_test, y_pred)
    return {
        "mae": mae,
        "mean_target": mean_target,
        "feature_means": mean_feat,
        "feature_stds": std_feat,
    }

if __name__ == "__main__":
    # tiny fixture
    X = [[1.0, 2.0], [2.0, 1.0], [3.0, 4.0], [4.0, 3.0]]
    y = [10.0, 12.0, 20.0, 22.0]
    result = train_and_evaluate(X, y)
    print("Result:", result)
