from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load model
model = pickle.load(open("Rainfall.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
imputer = pickle.load(open("imputer.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get values from form
        values = [float(x) for x in request.form.values()]
        print("User Input:", values)
        print("Number of inputs:", len(values))

        # Convert to array
        data = np.array([values])

        # Apply preprocessing
        data = imputer.transform(data)
        data = scaler.transform(data)

        # Predict
        prediction = model.predict(data)
        print("Prediction:", prediction)

        # Result
        if prediction[0] == 1:
            return render_template("chance.html")
        else:
            return render_template("noChance.html")

    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
