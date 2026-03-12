import pickle
import numpy as np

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

print("✅ Models and encoders loaded!")

# Get user input
years_lived = float(input("Enter Years Lived (in million years): "))
extinction_reason = input("Enter Extinction Reason: ")

# Validate extinction reason
if extinction_reason not in reason_encoder.classes_:
    print("🚨 Error: Invalid extinction reason!")
    exit()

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
