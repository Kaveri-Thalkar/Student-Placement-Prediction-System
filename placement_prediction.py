"""
Student Placement Prediction System
Beginner-friendly classification project.

IMPORTANT:
The supplied CSV is synthetic teaching data. It is not real student placement
data and model results should not be used for actual hiring decisions.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ---------------------------------------------------------
# 1. LOAD DATASET
# ---------------------------------------------------------
data = pd.read_csv("student_placement.csv")

print("First five rows:")
print(data.head())

print("\nDataset information:")
print(data.info())

print("\nMissing values in each column:")
print(data.isnull().sum())

# ---------------------------------------------------------
# 2. PREPARE FEATURES (X) AND TARGET (y)
# ---------------------------------------------------------
# X = information used to make a prediction
# y = answer the model learns to predict
X = data.drop("Placement_Status", axis=1)
y = data["Placement_Status"]

# ---------------------------------------------------------
# 3. SPLIT DATA INTO TRAINING AND TESTING SETS
# ---------------------------------------------------------
# The model learns from 80% and is tested on 20%.
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining rows:", len(X_train))
print("Testing rows:", len(X_test))

# ---------------------------------------------------------
# 4. CREATE AND TRAIN THE MODEL
# ---------------------------------------------------------
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

print("\nModel training completed!")

# ---------------------------------------------------------
# 5. MAKE PREDICTIONS ON TEST DATA
# ---------------------------------------------------------
y_pred = model.predict(X_test)

# ---------------------------------------------------------
# 6. EVALUATE THE MODEL
# ---------------------------------------------------------
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel accuracy: {accuracy * 100:.2f}%")

print("\nClassification report:")
print(classification_report(y_test, y_pred, zero_division=0))

# Confusion matrix
labels = ["Not Placed", "Placed"]
cm = confusion_matrix(y_test, y_pred, labels=labels)

plt.figure(figsize=(6, 4))
sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=labels,
    yticklabels=labels
)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Student Placement - Confusion Matrix")
plt.tight_layout()
plt.show()

# Feature importance
importance = pd.Series(
    model.feature_importances_,
    index=X.columns
).sort_values(ascending=True)

plt.figure(figsize=(8, 5))
importance.plot(kind="barh")
plt.xlabel("Importance")
plt.title("Feature Importance")
plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# 7. SAVE THE TRAINED MODEL
# ---------------------------------------------------------
joblib.dump(model, "placement_model.pkl")
print("\nModel saved as placement_model.pkl")

# ---------------------------------------------------------
# 8. PREDICT FOR A NEW STUDENT
# ---------------------------------------------------------
# Change these example values to test another student.
new_student = pd.DataFrame([{
    "CGPA": 8.5,
    "Tenth_Percentage": 85,
    "Twelfth_Percentage": 82,
    "Internships": 1,
    "Projects": 3,
    "Communication_Skills": 8,
    "Aptitude_Score": 80,
    "Technical_Skills": 8
}])

prediction = model.predict(new_student)[0]
probabilities = model.predict_proba(new_student)[0]
class_names = list(model.classes_)
placement_probability = probabilities[class_names.index("Placed")]

print("\nNew Student Prediction:")
print("Placement Status:", prediction)
print(f"Model estimated probability of Placed: {placement_probability * 100:.2f}%")

# This probability is a model output, not a guarantee of placement.
