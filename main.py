# Simple Digit Predictor

from sklearn.tree import DecisionTreeClassifier

# Training data (input -> output)
# Very simple numeric patterns
X = [
    [0], [1], [2], [3], [4],
    [5], [6], [7], [8], [9]
]
y = [0,1,2,3,4,5,6,7,8,9]

# Create and train model
model = DecisionTreeClassifier()
model.fit(X, y)

# User input
num = int(input("Enter a number between 0 and 9: "))

# Prediction
prediction = model.predict([[num]])

print(f"🤖 AI Prediction: The digit is {prediction[0]}")
