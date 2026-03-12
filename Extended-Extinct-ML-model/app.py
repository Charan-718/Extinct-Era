from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)  # Allow all domains to access this API

# Load models
with open("species_prediction_model.pkl", "rb") as file:
    species_model = pickle.load(file)

with open("habitat_prediction_model.pkl", "rb") as file:
    habitat_model = pickle.load(file)

# Load encoders
with open("label_encoder.pkl", "rb") as file:
    label_encoder = pickle.load(file)

with open("extinction_reason_encoder.pkl", "rb") as file:
    reason_encoder = pickle.load(file)

with open("habitat_encoder.pkl", "rb") as file:
    habitat_encoder = pickle.load(file)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    print("✅ Received Data:", data)
    
    try:
        years_lived = float(data['years_lived'])
        extinction_reason = data['extinction_reason']
        
        # Validate extinction reason
        if extinction_reason not in reason_encoder.classes_:
            return jsonify({'error': 'Unknown extinction reason'}), 400
        
        # Encode input
        encoded_reason = reason_encoder.transform([extinction_reason])[0]
        user_input = np.array([[years_lived, encoded_reason]])
        
        # Predict species & habitat
        predicted_species_label = species_model.predict(user_input)[0]
        predicted_habitat_label = habitat_model.predict(user_input)[0]
        
        # Convert labels back to names
        predicted_species = label_encoder.inverse_transform([predicted_species_label])[0]
        predicted_habitat = habitat_encoder.inverse_transform([predicted_habitat_label])[0]
        
        print(f"🎯 Predicted Species: {predicted_species}")
        print(f"🌍 Predicted Habitat: {predicted_habitat}")
        
        return jsonify({
            'predicted_species': predicted_species,
            'predicted_habitat': predicted_habitat
        })
    except Exception as e:
        print("❌ Error during prediction:", str(e))
        return jsonify({'error': 'Prediction failed'}), 500

if __name__ == "__main__":
    app.run(debug=True)
