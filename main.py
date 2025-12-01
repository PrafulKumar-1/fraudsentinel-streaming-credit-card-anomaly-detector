import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from datetime import datetime, timedelta
import random

# Generate synthetic credit card transaction data
def generate_transaction_data(num_samples=1000):
    data = []
    for i in range(num_samples):
        transaction_id = i + 1
        timestamp = datetime.now() - timedelta(days=random.randint(0, 30))
        amount = round(random.uniform(10, 500), 2)
        merchant_id = random.randint(100, 200)
        user_id = random.randint(1, 50)
        is_fraud = 0
        if random.random() < 0.01:  # Simulate 1% fraud rate
            is_fraud = 1
            amount = round(random.uniform(500, 2000), 2) # Fraudulent transactions tend to be higher
        data.append([transaction_id, timestamp, amount, merchant_id, user_id, is_fraud])
    return pd.DataFrame(data, columns=['transaction_id', 'timestamp', 'amount', 'merchant_id', 'user_id', 'is_fraud'])

# Create the synthetic dataset
df = generate_transaction_data()

# Feature Engineering (example: time-based feature)
df['hour'] = df['timestamp'].apply(lambda x: x.hour)

# Select features and target variable
features = ['amount', 'merchant_id', 'user_id', 'hour']
target = 'is_fraud'

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(df[features], df[target], test_size=0.2, random_state=42)

# Train a RandomForestClassifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Simulate a new incoming transaction (real-time scenario)
def predict_fraud(amount, merchant_id, user_id, timestamp):
    hour = timestamp.hour
    input_data = pd.DataFrame([[amount, merchant_id, user_id, hour]], columns=features)
    prediction = model.predict(input_data)[0]
    return prediction

# Example usage with a new transaction
new_transaction_amount = 600.00
new_transaction_merchant_id = 150
new_transaction_user_id = 25
new_transaction_timestamp = datetime.now()

fraud_prediction = predict_fraud(new_transaction_amount, new_transaction_merchant_id, new_transaction_user_id, new_transaction_timestamp)

if fraud_prediction == 1:
    print("Potential Fraudulent Transaction Detected!")
else:
    print("Transaction appears to be legitimate.")