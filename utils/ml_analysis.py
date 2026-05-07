from sklearn.ensemble import IsolationForest
import pandas as pd

def detect_outliers(df):

    numeric_cols = df.select_dtypes(include='number')

    if numeric_cols.shape[1] == 0:
        return None

    model = IsolationForest(contamination=0.05)

    predictions = model.fit_predict(numeric_cols)

    df['Outlier'] = predictions

    outliers = df[df['Outlier'] == -1]

    return outliers