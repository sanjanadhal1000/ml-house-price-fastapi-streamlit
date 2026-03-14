import joblib
from sklearn.metrics import mean_absolute_error, r2_score
from preprocessing import load_data, split_features_target
from sklearn.model_selection import train_test_split

# Load model
model = joblib.load("models/model.pkl")

# Load data
df = load_data("data/house_prices.csv")

X, y = split_features_target(df)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

predictions = model.predict(X_test)

print("MAE:", mean_absolute_error(y_test, predictions))
print("R2:", r2_score(y_test, predictions))