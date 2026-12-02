import mysql.connector
import pandas as pd

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bhavasql@0906",
    database="quickcommerce"
)

#Retrieve delivery records
query = "SELECT * FROM orders"

df = pd.read_sql(query, connection)

connection.close()

#Display first 5 records
print("\nFIRST 5 DELIVERY RECORDS")
print(df.head())

#Total orders
total_orders = len(df)

#Delayed orders
delayed_orders = df["is_delayed"].sum()

#Successful on-time orders
on_time_orders = total_orders - delayed_orders

#Average delivery time
average_time = df["delivery_minutes"].mean()

#Delay percentage
delay_percentage = (delayed_orders / total_orders) * 100

print("\nDELIVERY BUSINESS ANALYSIS")

print("Total Orders:", total_orders)
print("Delayed Orders:", delayed_orders)
print("On-time Orders:", on_time_orders)

print("Average Delivery Time:", round(average_time, 2), "minutes")

print("Delay Percentage:", round(delay_percentage, 2), "%")

#Traffic analysis
print("\nORDERS BY TRAFFIC")

print(df["traffic"].value_counts())

#Average delivery time by traffic
print("\nAVERAGE DELIVERY TIME BY TRAFFIC")

print(df.groupby("traffic")["delivery_minutes"].mean())