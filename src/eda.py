def kpis(df):
    return {
        "Total Sales": df["Sales"].sum(),
        "Total Orders": df["Order_ID"].nunique(),
        "Average Order Value": round(df["Sales"].mean(), 2)
    }