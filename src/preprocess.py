import pandas as pd
from sklearn.preprocessing import LabelEncoder

def load_data():
    data = pd.read_csv("data/student_data.csv")
    le = LabelEncoder()
    data["dropout_risk"] = le.fit_transform(data["dropout_risk"])
    return data
