import pandas as pd
def loader():
    data=pd.read_csv(r"D:\Mission JAN\Personal expense tracker\Data\personal_expense_dataset.csv")
    clean_dt=data.dropna()
    return clean_dt

