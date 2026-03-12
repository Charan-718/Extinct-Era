import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import numpy as np

# Read dataset
df = pd.read_csv("extinct_species_dataset.csv")

# Prepare feature and target variables
X = df[['Years_Lived (Million Years)', 'Extinction_Reason']].copy()
y = df['Species_Name']

# Label encoding for categorical data
le = LabelEncoder()
X.loc[:, 'Extinction_Reason'] = le.fit_transform(X['Extinction_Reason'])

# Feature scaling
scaler = StandardScaler()
X.loc[:, 'Years_Lived (Million Years)'] = scaler.fit_transform(X[['Years_Lived (Million Years)']])

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Model prediction on test data
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2%}")

# Output confusion matrix and classification report
print("\nConfusion Matrix:")
cm = confusion_matrix(y_test, y_pred)
print(cm)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Plot confusion matrix
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=model.classes_, yticklabels=model.classes_)
plt.title("Confusion Matrix Heatmap")
plt.xlabel("Predicted Species")
plt.ylabel("Actual Species")
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.show()

# Function to predict species and habitat based on user input
def predict_species_and_habitat(years_lived, extinction_reason):
    # Create input as a DataFrame with correct feature names
    user_input_df = pd.DataFrame([[years_lived, extinction_reason]],
                                 columns=['Years_Lived (Million Years)', 'Extinction_Reason'])

    # Encode and scale input just like training
    user_input_df['Extinction_Reason'] = le.transform(user_input_df['Extinction_Reason'])
    user_input_df['Years_Lived (Million Years)'] = scaler.transform(user_input_df[['Years_Lived (Million Years)']])

    # Predict species
    predicted_species_name = model.predict(user_input_df)[0]

    # Output the prediction
    print(f"Predicted Species: {predicted_species_name}")


# Example usage
years_lived = float(input("Enter Years Lived (in million years): "))
extinction_reason = input("Enter Extinction Reason: ")

predict_species_and_habitat(years_lived, extinction_reason)
