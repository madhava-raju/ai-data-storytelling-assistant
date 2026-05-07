def dataset_summary(df):

    summary = {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": df.isnull().sum().to_dict(),
        "Numerical Columns": df.select_dtypes(include='number').columns.tolist(),
        "Categorical Columns": df.select_dtypes(include='object').columns.tolist()
    }

    return summary