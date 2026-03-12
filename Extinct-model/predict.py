import numpy as np
import pandas as pd
from model import train_model  # Import from model.py

def load_model_and_predict():
    # Load trained model, extinction reason encoder, and scaler
    model, reason_encoder, scaler = train_model()

    # Get user input
    years_lived = float(input("Enter Years Lived (in million years): "))
    extinction_reason = input("Enter Extinction Reason: ")

    # Validate extinction reason
    if extinction_reason not in reason_encoder.classes_:
        print("🚨 Error: Invalid extinction reason!")
        return

    # Encode extinction reason
    encoded_reason = reason_encoder.transform([extinction_reason])[0]

    # Format input with column names
    user_input = pd.DataFrame([[years_lived, encoded_reason]],
                              columns=['Years_Lived (Million Years)', 'Extinction_Reason'])

    # Scale input
    user_input['Years_Lived (Million Years)'] = scaler.transform(user_input[['Years_Lived (Million Years)']])

    # Predict directly
    predicted_species_name = model.predict(user_input)[0]

    # Output prediction
    print(f"🎯 Predicted Species: {predicted_species_name}")

# Run prediction
load_model_and_predict()
