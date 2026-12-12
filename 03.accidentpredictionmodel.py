import pandas
from sklearn import tree
from sklearn.model_selection import train_test_split
import joblib
from sklearn.metrics import accuracy_score

df = pandas.read_csv('accidents.csv')

# Prepare features and labels
features = df[['Speed', 'Weather', 'RoadType', 'TimeOfDay', 'VehicleType', 'TrafficDensity']]
labels = df['Severity']  # Convert labels to a Series

# Train the decision tree model
X_train, X_test, y_train, y_test = train_test_split(features, labels, test_size=0.2, random_state=42)

model = tree.DecisionTreeClassifier()
model.fit(X_train, y_train)

# Predict using the model

# 1. Speed is in km/hr
# 2. Weather Condition (1 = Clear, 2 = Rainy, 3 = Fog) 
# 3. Road Type (1 = Highway, 2 = City Road, 3 = Rural Road) 
# 4. Time of Day (1 = Morning, 2 = Afternoon, 3 = Night) 
# 5. Vehicle Type (1 = Car, 2 = Motorcycle, 3 = Truck) 
# 6. Traffic Density (1 = Low, 2 = Medium, 3 = High) 

# Sample input data for prediction (make sure it matches feature names)
input_data = pandas.DataFrame([[80, 2, 1, 1, 2, 1]], 
                              columns=['Speed', 'Weather', 'RoadType', 'TimeOfDay', 'VehicleType', 'TrafficDensity'])

# Predict on the test set
y_pred = model.predict(X_test)
print("Test Predictions:", y_pred)

# Predict using the trained model
print("Our Severity:", model.predict(input_data)[0])

# Calculate accuracy
# accuracy = accuracy_score(y_test, y_pred)
# print(f"Model Accuracy: {accuracy:.2f}")

# Save the trained model
joblib.dump(model, 'accident_ready.joblib')
print('Accident prediction model successfully done...')
