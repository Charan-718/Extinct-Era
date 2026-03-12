from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import pickle

app = Flask(__name__)
CORS(app)  # Allow all domains to access this API
# 🔹 Load trained encoders and model
with open("extinction_reason_encoder.pkl", "rb") as f:  # ✅ Correct filename
    reason_encoder = pickle.load(f)

with open("label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

with open("extinct_species_model.pkl", "rb") as f:  # ✅ Correct filename
    model = pickle.load(f)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    print("✅ Received Data:", data)

    try:
        years_lived = np.array([[float(data['years_lived'])]])  # Ensure correct format
        extinction_reason = data['extinction_reason']

        # Debugging Logs
        print(f"🧐 Checking extinction reason: {extinction_reason}")
        print(f"🔍 Available reasons in encoder: {list(reason_encoder.classes_)}")

        # Check if extinction reason exists in encoder
        if extinction_reason not in reason_encoder.classes_:
            print("🚨 Error: Extinction reason not found in encoder!")
            return jsonify({'error': 'Unknown extinction reason'}), 400

        # Encode the extinction reason
        encoded_reason = reason_encoder.transform([extinction_reason]).reshape(-1, 1)
        print(f"✅ Encoded Extinction Reason: {extinction_reason} -> {encoded_reason}")

        # Combine features
        input_features = np.hstack((years_lived, encoded_reason))
        print(f"📊 Final Input for Model: {input_features}")

        # Predict
        prediction = model.predict(input_features)
        predicted_species = label_encoder.inverse_transform(prediction)

        print(f"🎯 Predicted Label: {prediction}, Predicted Species: {predicted_species[0]}")
        return jsonify({'predicted_species': predicted_species[0]})

    except Exception as e:
        print("❌ Error during prediction:", str(e))
        return jsonify({'error': 'Prediction failed'}), 500

if __name__ == "__main__":
    app.run(debug=True)
