import pickle
import numpy as np

# Load the trained model
with open("extinct_species_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load the label encoder for converting species names
with open("label_encoder.pkl", "rb") as file:
    label_encoder = pickle.load(file)

# Load the encoder for 'Extinction_Reason'
with open("extinction_reason_encoder.pkl", "rb") as file:  # ✅ Correct filename
    extinction_encoder = pickle.load(file)

print("Model and encoders loaded successfully ✅")

# Get user input
years_lived = float(input("Enter Years Lived (in million years): "))
extinction_reason = input("Enter Extinction Reason: ")  # e.g., "Climate Change"

# Convert 'Extinction Reason' from String → Encoded Integer
if extinction_reason in extinction_encoder.classes_:
    extinction_reason_encoded = extinction_encoder.transform([extinction_reason])[0]
else:
    print("Error: Invalid extinction reason provided!")
    exit()

# Prepare input for prediction
user_input = np.array([[years_lived, extinction_reason_encoded]])

# Make prediction
predicted_species_label = model.predict(user_input)[0]

# Convert the **numeric prediction back to species name**
predicted_species_name = label_encoder.inverse_transform([predicted_species_label])[0]
print(f"Predicted Species: {predicted_species_name} 🦖✅")