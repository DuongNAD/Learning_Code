"""
Homework 2: Cleaning Data Using Pandas
=======================================
Course: GCI World 2026 September (University of Tokyo)
Assignment: HW2 for Session 3
Deadline: Thu, Oct 15, 2026 (11:00 UTC)
"""

import os
import pandas as pd
import numpy as np


def homework(anime_data_extracted):
    grouped = anime_data_extracted.groupby('Type')
    result = grouped['Score'].mean().sort_values(ascending=False)
    return result



if __name__ == '__main__':
    anime_data = pd.read_csv("data/anime.csv")
    clean_data = anime_data[anime_data['Score'] != 'Unknown'].copy()
    clean_data['Score'] = pd.to_numeric(clean_data['Score'])
    print(homework(clean_data))
    pass
