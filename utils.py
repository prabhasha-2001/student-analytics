import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression

def calculate_grades(df, pass_mark):
    df['Total'] = df.iloc[:, 1:6].sum(axis=1)
    df['Average'] = df.iloc[:, 1:6].mean(axis=1)

    def get_grade(avg):
        if avg >= 75: return 'A'
        if avg >= 60: return 'B'
        if avg >= pass_mark: return 'C'
        return 'F'
    
    df['Grade'] = df['Average'].apply(get_grade)
    df['Rank'] = df['Average'].rank(ascending=False, method='min')
    return df

def train_ml_model(df, pass_mark):
    X = df[['Programming', 'Database', 'Networking', 'WebDev', 'AI']]
    y = (df['Average'] >= pass_mark).astype(int)

    model = LogisticRegression()
    model.fit(X, y) 
    return model