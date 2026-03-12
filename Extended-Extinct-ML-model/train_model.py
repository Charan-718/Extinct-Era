import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import pickle

# Load dataset
file_path = "extinct_species_dataset_with_habitat.csv"  # Ensure the correct path
df = pd.read_csv(file_path)

# Encode species names
species_encoder = LabelEncoder()
df["Species_Label"] = species_encoder.fit_transform(df["Species_Name"])

# Encode extinction reason
reason_encoder = LabelEncoder()
df["Extinction_Reason_Encoded"] = reason_encoder.fit_transform(df["Extinction_Reason"])

# Encode habitat
habitat_encoder = LabelEncoder()
df["Habitat_Label"] = habitat_encoder.fit_transform(df["Habitat"])

# Define features (X) and target variable (y)
X = df[["Years_Lived (Million Years)", "Extinction_Reason_Encoded"]]
y_species = df["Species_Label"]
y_habitat = df["Habitat_Label"]

# Train-test split
X_train, X_test, y_species_train, y_species_test = train_test_split(X, y_species, test_size=0.2, random_state=42)
_, _, y_habitat_train, y_habitat_test = train_test_split(X, y_habitat, test_size=0.2, random_state=42)

# Train models
species_model = DecisionTreeClassifier()
species_model.fit(X_train, y_species_train)

habitat_model = DecisionTreeClassifier()
habitat_model.fit(X_train, y_habitat_train)

print("✅ Models trained successfully!")

# Save models
with open("species_prediction_model.pkl", "wb") as file:
    pickle.dump(species_model, file)

with open("habitat_prediction_model.pkl", "wb") as file:
    pickle.dump(habitat_model, file)

# Save encoders
with open("label_encoder.pkl", "wb") as file:
    pickle.dump(species_encoder, file)

with open("extinction_reason_encoder.pkl", "wb") as file:
    pickle.dump(reason_encoder, file)

with open("habitat_encoder.pkl", "wb") as file:
    pickle.dump(habitat_encoder, file)

print("✅ Models and encoders saved successfully!")
