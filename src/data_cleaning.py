def clean_data(df):
    df.drop_duplicates(inplace=True)
    df.ffill(inplace=True)
    return df