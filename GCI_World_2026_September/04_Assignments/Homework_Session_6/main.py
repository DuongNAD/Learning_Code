"""
Homework 5: Model Evaluation (Pipeline & k-Fold Cross-Validation)
=================================================================
Course: GCI World 2026 September (University of Tokyo)
Assignment: HW5 for Session 6
Deadline: Thu, Nov 5, 2026 (11:00 UTC / 18:00 VN)
"""

import numpy as np
import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC


def homework(X_train, y_train, model_type, k):
    """
    Select a classification model based on model_type, build a Pipeline with
    StandardScaler() and the classifier, evaluate it with k-fold cross-validation
    on (X_train, y_train), and return the mean accuracy as a float.

    Supported model_type values:
    - 'logistic_regression'
    - 'decision_tree'
    - 'svm'
    """
    # TODO: 1. Chọn bộ phân loại tương ứng với model_type ('logistic_regression', 'decision_tree', 'svm')
    # TODO: 2. Khởi tạo Pipeline gồm StandardScaler() và bộ phân loại đã chọn
    # TODO: 3. Chạy cross_val_score với cv=k trên (X_train, y_train) và trả về độ chính xác trung bình kiểu float
    mean_score = None
    return mean_score


if __name__ == "__main__":
    data = load_breast_cancer(as_frame=True)
    X = data.frame.drop(columns=["target"])
    y = data.frame["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("Test Case 1 (logistic_regression, k=5):", homework(X_train, y_train, "logistic_regression", 5))
    print("Test Case 2 (decision_tree, k=3):", homework(X_train, y_train, "decision_tree", 3))
    print("Test Case 3 (svm, k=5):", homework(X_train, y_train, "svm", 5))
