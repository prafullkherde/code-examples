## Problem to solve
We want to predict a numeric target from numeric features while keeping preprocessing, training, prediction, and evaluation separate so that no information from the test set leaks into the model.

## Mental model
1. Split the data into train and test.
2. Compute preprocessing parameters (mean and std) on the training features only.
3. Transform both sets with those parameters.
4. Fit a simple estimator (mean of the target) on the transformed training data.
5. Predict on the transformed test data and compute a metric (mean absolute error).

## Code map
- **src/example.py** – public function `train_and_evaluate` that receives features and target, returns a dict with `mae` and the fitted parameters.
- **tests/test_example.py** – unit tests for correct behaviour and for handling invalid inputs.

## Run
```bash
python -m src.example   # runs the demo in __main__
python -m unittest discover -s tests
```

## Validation
The tests check that:
* the returned MAE matches a hand‑calculated value on a tiny fixture;
* a `ValueError` is raised when the input shapes are inconsistent.

## Trade-offs
* **Simplicity vs realism** – The estimator is a constant‑mean predictor; it demonstrates the pipeline mechanics without needing external libraries.
* **Speed vs flexibility** – Using only the standard library makes the code portable but limits the choice of sophisticated models.
* **Transparency vs performance** – All steps are explicit, which helps learning, but in practice you would use vectorised libraries for speed.

## Limitations
* Works only for 2‑dimensional numeric data.
* No support for categorical features, missing values, or multi‑output targets.
* Accuracy is limited by the trivial estimator used.

## Video storyboard
### Scene 1
**Narration**: "First we split the data so the model never sees the test rows during training."
**Visual**: A diagram showing a dataset divided into a training block and a test block.
**Code moment**: `train_idx, test_idx = _train_test_split(X, y, test_size=0.4)`

### Scene 2
**Narration**: "Next we compute the mean and standard deviation on the training features and use them to scale both sets."
**Visual**: Two arrows: one from training data to a box labeled “compute μ, σ”, another from both sets to a box labeled “scale”.
**Code moment**: `mean, std = _fit_scaler(X_train); X_train_s = _apply_scaler(X_train, mean, std); X_test_s = _apply_scaler(X_test, mean, std)`

### Scene 3
**Narration**: "Finally we fit a mean‑target estimator, predict on the test set, and report the mean absolute error."
**Visual**: A simple chart with a flat line representing the constant prediction and scattered true values.
**Code moment**: `pred = [y_train.mean()] * len(y_test); mae = _mae(y_test, pred)`
