import matplotlib.pyplot as plt
import seaborn as sb
import numpy as np
import pandas as pd
df=pd.read_csv("Penguins_Data.csv")
print(df.head())
print(df.columns)
sb.pairplot(df)
plt.show()
corr_matrix = df.select_dtypes(include=['number']).corr()
sb.heatmap(corr_matrix,annot=True)
plt.show()