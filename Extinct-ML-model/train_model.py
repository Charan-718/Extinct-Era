import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import pickle

# Load dataset
file_path = "extinct_species_dataset.csv"  # Ensure the correct path
df = pd.read_csv(file_path)

# Check for missing values
print(df.isnull().sum())

# Check distinct species count
print(df['Species_Name'].value_counts())

# Encode species names into numbers
species_encoder = LabelEncoder()
df['Species_Label'] = species_encoder.fit_transform(df['Species_Name'])
print(dict(zip(species_encoder.classes_, species_encoder.transform(species_encoder.classes_))))

# Encode 'Extinction_Reason' column before splitting
reason_encoder = LabelEncoder()
df['Extinction_Reason_Encoded'] = reason_encoder.fit_transform(df['Extinction_Reason'])

# Define features (X) and target variable (y)
X = df[['Years_Lived (Million Years)', 'Extinction_Reason_Encoded']]
y = df['Species_Label']

# Perform train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"Training set size: {len(X_train)}")
print(f"Testing set size: {len(X_test)}")

# Initialize and train the model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

print("Model training complete! 🎉")

# Save the trained model
with open("extinct_species_model.pkl", "wb") as file:
    pickle.dump(model, file)
print("Model saved as extinct_species_model.pkl ✅")

# Save the Label Encoders
with open("label_encoder.pkl", "wb") as file:
    pickle.dump(species_encoder, file)

with open("extinction_reason_encoder.pkl", "wb") as file:  # ✅ Correct filename
    pickle.dump(reason_encoder, file)

print("Encoders saved successfully ✅")
