from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from xgboost import XGBRegressor

def create_pipeline():

    numeric_features = ["Area", "Bedrooms", "Bathrooms", "Age"]
    categorical_features = ["Location", "Property_Type"]

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", "passthrough", numeric_features),
            ("cat", OneHotEncoder(drop="first"), categorical_features)
        ]
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", XGBRegressor(n_estimators=100, random_state=42))
        ]
    )

    return pipeline