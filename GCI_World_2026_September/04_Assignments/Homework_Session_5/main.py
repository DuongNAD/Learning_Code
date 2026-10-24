"""
Homework 4: Supervised Learning (Simple Linear Regression & R-squared)
======================================================================
Course: GCI World 2026 September (University of Tokyo)
Assignment: HW4 for Session 5
Deadline: Fri, Oct 30, 2026 (11:00 UTC / 18:00 VN)
"""

import numpy as np
import pandas as pd
from sklearn import linear_model


def homework(anime_data_extracted, X_column, Y_column):
    """
    Fit a simple linear regression model using X_column as the explanatory
    variable and Y_column as the target variable, then return the R-squared
    (coefficient of determination) as a float.

    Parameters
    ----------
    anime_data_extracted : pd.DataFrame
        Preprocessed anime dataset.
    X_column : str
        Explanatory variable column name.
    Y_column : str
        Target variable column name.

    Returns
    -------
    float
        Coefficient of determination (R-squared).
    """
    # TODO: 1. Trích xuất ma trận đặc trưng 2 chiều X từ cột X_column và vector mục tiêu y từ cột Y_column
    # TODO: 2. Khởi tạo và huấn luyện mô hình hồi quy tuyến tính từ linear_model
    # TODO: 3. Tính hệ số xác định R-squared và trả về kết quả kiểu float
    result = None
    return result


if __name__ == "__main__":
    # Load and clean the dataset following Section 1 (Preparation)
    anime_data = pd.read_csv("data/anime.csv")
    anime_data_extracted = anime_data[anime_data["Score"] != "Unknown"].copy()
    anime_data_extracted["Score"] = pd.to_numeric(anime_data_extracted["Score"])

    # Test Case 1: Full prepared dataset (expected ~ 0.954...)
    ans1 = homework(anime_data_extracted, X_column="Members", Y_column="Completed")
    print("Test Case 1 (Members -> Completed):", ans1)

    # Test Case 2: Perfect linear relationship (expected: 1.0)
    case_2_data = pd.DataFrame({"X": [1, 2, 3, 4], "Y": [2, 4, 6, 8]})
    ans2 = homework(case_2_data, X_column="X", Y_column="Y")
    print("Test Case 2 (expected 1.0):", ans2)

    # Test Case 3: Non-perfect linear relationship (expected ~ 0.2)
    case_3_data = pd.DataFrame({"X": [1, 2, 3, 4], "Y": [1, 2, 1, 2]})
    ans3 = homework(case_3_data, X_column="X", Y_column="Y")
    print("Test Case 3 (expected ~0.2):", ans3)
