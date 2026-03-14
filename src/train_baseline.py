import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import joblib

# Load dataset
df = pd.read_csv("data/house_prices.csv")

# Drop ID column
df = df.drop(columns=["Property_ID"])

# Rename columns to lowercase (clean practice)
df.columns = df.columns.str.lower()

# Encode categorical features
df = pd.get_dummies(df, columns=["location", "property_type"], drop_first=True)

# Split features and target
X = df.drop("price", axis=1)
y = df["price"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Models to compare
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
    "XGBoost": XGBRegressor(n_estimators=100, random_state=42)
}

results = {}

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)

    results[name] = {"MAE": mae, "R2": r2}

    print(f"\n{name}")
    print("MAE:", mae)
    print("R2:", r2)

# Train final model (XGBoost)
best_model = XGBRegressor(n_estimators=100, random_state=42)
best_model.fit(X_train, y_train)

# Save model
joblib.dump(best_model, "backend/models/best_model.pkl")

print("\nBest model saved successfully!")