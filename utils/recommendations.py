def generate_recommendations(df):

    recommendations = []

    numeric_cols = df.select_dtypes(include='number').columns

    for col in numeric_cols:

        mean_value = df[col].mean()

        recommendations.append(
            f"Monitor '{col}' as average value is {mean_value:.2f}"
        )

    return recommendations