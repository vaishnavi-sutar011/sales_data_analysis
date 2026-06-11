import pandas as pd

data = {
    "order_id": [1,2,3,4,5,6,7,8],
    "product": ["Laptop","Mouse","Keyboard","Laptop","Mouse","Keyboard","Mouse","Laptop"],
    "category": ["Electronics","Electronics","Electronics","Electronics","Electronics","Electronics","Electronics","Electronics"],
    "price": [50000,500,1500,52000,550,1600,600,51000],
    "quantity": [1,2,1,1,3,2,2,1],
    "date": ["2024-01-01","2024-01-02","2024-01-03","2024-01-04","2024-01-05","2024-01-06","2024-01-07","2024-01-08"]
}

df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df['sales'] = df['price'] * df['quantity']
total_sales = df['sales'].sum()
print("Total Sales:", total_sales)
top_product = df.groupby('product')['sales'].sum().sort_values(ascending=False)
print(top_product)
daily_sales = df.groupby('date')['sales'].sum()
print(daily_sales)
import matplotlib.pyplot as plt

daily_sales.plot()
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.show()