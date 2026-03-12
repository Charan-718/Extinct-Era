import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

def train_model():  # Ensure this function is defined here
    # Model training code here...
    return model, le, scaler

df = pd.read_csv("extinct_species_dataset.csv")

X = df[['Years_Lived (Million Years)', 'Extinction_Reason']].copy()
y = df['Species_Name']


le = LabelEncoder()
X.loc[:, 'Extinction_Reason'] = le.fit_transform(X['Extinction_Reason'])


scaler = StandardScaler()
X.loc[:, 'Years_Lived (Million Years)'] = scaler.fit_transform(X[['Years_Lived (Million Years)']])


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)


y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2%}")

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
