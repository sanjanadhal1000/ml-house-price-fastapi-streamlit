import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

from preprocessing import load_data, split_features_target
from pipeline import create_pipeline

# Load dataset
df = load_data("data/house_prices.csv")

X, y = split_features_target(df)

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create pipeline
pipeline = create_pipeline()

# Train
pipeline.fit(X_train, y_train)

# Predict
predictions = pipeline.predict(X_test)

print("R2 Score:", r2_score(y_test, predictions))

# Save model
joblib.dump(pipeline, "models/model.pkl")

print("Model saved successfully!")