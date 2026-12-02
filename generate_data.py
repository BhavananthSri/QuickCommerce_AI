import mysql.connector
import random

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bhavasql@0906",
    database="quickcommerce"
)

cursor = connection.cursor()

traffic_options = ["Low", "Medium", "High"]
weather_options = ["Clear", "Rainy", "Cloudy"]
zone_options = ["North", "South", "East", "West"]

query = """
INSERT INTO orders
(order_id, distance_km, traffic, weather,
 delivery_minutes, is_delayed, city_zone)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

records = []

for order_id in range(1, 201):

    distance = round(random.uniform(1, 15), 2)
    traffic = random.choice(traffic_options)
    weather = random.choice(weather_options)
    zone = random.choice(zone_options)

    delivery_time = random.randint(15, 60)

    if delivery_time > 35:
        delayed = 1
    else:
        delayed = 0

    records.append((
        order_id,
        distance,
        traffic,
        weather,
        delivery_time,
        delayed,
        zone
    ))

cursor.executemany(query, records)

connection.commit()

print("200 delivery records inserted successfully!")

cursor.close()
connection.close()