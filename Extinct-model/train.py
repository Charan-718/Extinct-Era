import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report

# Load dataset
df = pd.read_csv("extinct_species_dataset.csv")

# Prepare features and target (make a copy to avoid warnings)
X = df[['Years_Lived (Million Years)', 'Extinction_Reason']].copy()
y = df['Species_Name']

# Encode categorical feature
le = LabelEncoder()
X.loc[:, 'Extinction_Reason'] = le.fit_transform(X['Extinction_Reason'])

# Scale the numerical feature
scaler = StandardScaler()
X.loc[:, 'Years_Lived (Million Years)'] = scaler.fit_transform(X[['Years_Lived (Million Years)']])

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2%}")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

