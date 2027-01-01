Problem
We need to evaluate a model without contaminating training statistics with test data.

Context
A data‑science bootcamp exercise where students must implement a safe train‑test split, scaling, and a trivial estimator using only the Python standard library.

Decision
Use a constant‑mean predictor (the average of the training targets) and manual column‑wise standardisation. This keeps the code short, avoids external dependencies, and highlights leakage pitfalls.

Implementation
The `train_and_evaluate` function (see implementation) performs:
1. A manual train‑test split.
2. Fit a scaler on training features only.
3. Apply the scaler to both splits.
4. Fit the mean‑target estimator on the training targets.
5. Predict on the test set and compute MAE.

Validation
The unit test `test_basic` reproduces the exact split and checks that the computed MAE (10.0) matches the hand‑calculated value. An additional test confirms that mismatched input lengths raise `ValueError`.

Trade-offs
* **Educational clarity** – All steps are explicit, making the leakage issue obvious.
* **Model power** – A constant predictor is not useful in practice; real projects would swap in a scikit‑learn estimator.
* **Performance** – Pure Python loops are slower than NumPy but sufficient for tiny teaching datasets.

Limitations
* Only works for small, dense numeric matrices.
* No handling of missing values or categorical data.
* The metric is limited to MAE; other metrics would need extra code.
