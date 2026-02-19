import pandas as pd
import pickle
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

# Load data
data = pd.read_csv("Weather Training Data.csv")

# Clean column names
data.columns = data.columns.str.strip()

# Convert values (IMPORTANT)
data['RainTomorrow'] = pd.to_numeric(data['RainTomorrow'], errors='coerce')
data['RainToday'] = pd.to_numeric(data['RainToday'], errors='coerce')

# Remove missing target
data = data.dropna(subset=['RainTomorrow'])

# Features
features = [
    'MinTemp', 'MaxTemp', 'Rainfall',
    'Humidity9am', 'Humidity3pm',
    'Pressure9am', 'Pressure3pm',
    'Temp9am', 'Temp3pm',
    'RainToday'
]

X = data[features]
y = data['RainTomorrow']

# Handle missing values
imputer = SimpleImputer(strategy='mean')
X = imputer.fit_transform(X)

# Scaling
scaler = StandardScaler()
X = scaler.fit_transform(X)

# Train model
model = RandomForestClassifier()
model.fit(X, y)

print("Model trained successfully")

# Save model (IMPORTANT)
pickle.dump(model, open("Rainfall.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))
pickle.dump(imputer, open("imputer.pkl", "wb"))
