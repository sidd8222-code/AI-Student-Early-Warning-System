from sklearn.ensemble import RandomForestClassifier
import pickle
from preprocess import load_data

data = load_data()

X = data.drop("dropout_risk", axis=1)
y = data["dropout_risk"]

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

pickle.dump(model, open("model/risk_model.pkl", "wb"))

print("MODEL TRAINED SUCCESSFULLY")
