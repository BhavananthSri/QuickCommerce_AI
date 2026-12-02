import mysql.connector
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bhavasql@0906",
    database="quickcommerce"
)


df = pd.read_sql("SELECT * FROM orders", connection)

connection.close()

X = df[["distance_km", "traffic", "weather"]]

y = df["is_delayed"]

#Separate numerical and categorical columns
preprocessor = ColumnTransformer(
    transformers=[
        ("categorical",
         OneHotEncoder(handle_unknown="ignore"),
         ["traffic", "weather"])
    ],
    remainder="passthrough"
)

#Create machine learning pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression())
])

#Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

#Train model
model.fit(X_train, y_train)

#Predict test data
predictions = model.predict(X_test)

#Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("MODEL TRAINED SUCCESSFULLY!")

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions))

#Test one new delivery
new_delivery = pd.DataFrame([{
    "distance_km": 10,
    "traffic": "High",
    "weather": "Rainy"
}])

result = model.predict(new_delivery)

print("\nNEW DELIVERY PREDICTION:")

if result[0] == 1:
    print("Delivery may be delayed!")
else:
    print("Delivery may arrive on time!")