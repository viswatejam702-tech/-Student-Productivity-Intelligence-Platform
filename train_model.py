import pandas as pd
import joblib

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

DATA_PATH = "student_phone_addiction_affects_on_productivity(in).csv"

df = pd.read_csv(DATA_PATH)

target = "productivity_score"

numeric_cols = df.select_dtypes(
include=["int64","float64"]
).columns

imputer = SimpleImputer(strategy="median")

df[numeric_cols] = imputer.fit_transform(
df[numeric_cols]
)

le = LabelEncoder()

df["addiction_level"] = le.fit_transform(
df["addiction_level"]
)

X = df.drop(target, axis=1)

y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
X,
y,
test_size=0.20,
random_state=42
)

model = RandomForestRegressor(
n_estimators=500,
max_depth=15,
min_samples_split=5,
random_state=42,
n_jobs=-1
)

model.fit(X_train, y_train)

joblib.dump(model, "rf_model.pkl")
joblib.dump(list(X.columns), "columns.pkl")
joblib.dump(le, "label_encoder.pkl")

print("Model Saved Successfully")
