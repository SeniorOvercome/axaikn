# free signals: https://194-242-56-10.sslip.io/m/gh
import pandas as pd

df = pd.read_csv("data_clean.csv")
print(df.groupby("region")["score"].mean())
