# Day 07: Comparing Machine Learning Models

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load the Iris dataset
iris = load_iris()

# X contains flower measurements
X = iris.data

# y contains the correct flower types
y = iris.target

# Split the dataset into training and testing parts
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training examples:", len(X_train))
print("Testing examples:", len(X_test))

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# Create three machine learning models

logistic_model = LogisticRegression(max_iter=200)

decision_model = DecisionTreeClassifier(random_state=42)

random_forest_model = RandomForestClassifier(random_state=42)

print("Three models created successfully!")

# Train the three models

logistic_model.fit(X_train, y_train)

decision_model.fit(X_train, y_train)

random_forest_model.fit(X_train, y_train)

print("All three models trained successfully!")

# Make predictions using all three models

logistic_predictions = logistic_model.predict(X_test)

decision_predictions = decision_model.predict(X_test)

random_forest_predictions = random_forest_model.predict(X_test)

print("Predictions completed successfully!")

print("\nLogistic Regression Predictions:")
print(logistic_predictions)

print("\nDecision Tree Predictions:")
print(decision_predictions)

print("\nRandom Forest Predictions:")
print(random_forest_predictions)

from sklearn.metrics import accuracy_score

# Calculate accuracy for each model

logistic_accuracy = accuracy_score(y_test, logistic_predictions)

decision_accuracy = accuracy_score(y_test, decision_predictions)

random_forest_accuracy = accuracy_score(y_test, random_forest_predictions)

# Display results

print("\nMODEL ACCURACY COMPARISON")

print("Logistic Regression:",
      round(logistic_accuracy * 100, 2), "%")

print("Decision Tree:",
      round(decision_accuracy * 100, 2), "%")

print("Random Forest:",
      round(random_forest_accuracy * 100, 2), "%")

# Compare model accuracy

results = {
    "Logistic Regression": logistic_accuracy,
    "Decision Tree": decision_accuracy,
    "Random Forest": random_forest_accuracy
}

# Find the best model
best_model = max(results, key=results.get)

print("\nBEST PERFORMING MODEL")
print("Model:", best_model)
print("Accuracy:", round(results[best_model] * 100, 2), "%")