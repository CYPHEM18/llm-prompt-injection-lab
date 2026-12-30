
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle

# Load the handwritten digits dataset
X, y = load_digits(return_X_y=True)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, random_state=0
)

# Initialize the classifier
model = LogisticRegression(max_iter=2000)

# Train the model
model.fit(X_train, y_train)

# Evaluate accuracy
print("accuracy:", model.score(X_test, y_test))

# Save the trained model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")
