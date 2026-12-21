
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(r"D:\New folder\Python\market.csv")#r=default
result = df.groupby(["Product"])["Quantity"].sum().reset_index()

print('Sales Distribution')
print('\n')
print(result)

plt.title('Sales Distribution - Pie chart')
plt.pie(result['Quantity'], labels=result['Product'])
plt.show()





