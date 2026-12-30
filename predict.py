
import pickle
from sklearn.datasets import load_digits

# Load the saved model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Load a sample digit
X, y = load_digits(return_X_y=True)

# Select a sample
sample = X[0].reshape(1, -1)

# Make prediction
prediction = model.predict(sample)

print("Predicted digit:", prediction[0])
print("Actual digit:", y[0])
