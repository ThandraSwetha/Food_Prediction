# import pandas as pd  # data frame 
# import numpy as np # for numeric operations 
# from sklearn.ensemble import RandomForestClassifier # ml model
# from sklearn.model_selection import train_test_split 
# import joblib # to save the model 
# import mlflow 
# import mlflow.sklearn 


# # dataset load from the mongoDB 
# df = pd.read_csv("food_dataset.csv")


# # now we need to identify 

import pandas as pd
from pymongo import MongoClient
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib

client = MongoClient("mongodb://localhost:27017")

db = client["Food_database"]
collection = db["food"]


data = list(collection.find({}, {"_id": 0}))  
df = pd.DataFrame(data)

label_encoders = {}
encode_columns = ["mood", "time_of_day", "diet", "food_prediction"]

for col in encode_columns:
    le = LabelEncoder() # is used to convert into o , 1's
    df[col] = le.fit_transform(df[col]) # fit_transform ==> will covert string to num and to get reverse we use riverse_trandform
    # here we are update the particular col with num and inserting in same col only 
    label_encoders[col] = le # we are storing the coverted in dict 

X = df.drop(columns=["food_prediction"])
y = df["food_prediction"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

joblib.dump(model, "food_model.pkl")
joblib.dump(label_encoders, "label_encoders.pkl")

accuracy = model.score(X_test, y_test)
print(f"✅ Model trained successfully! Accuracy: {accuracy:.2f}")

# now create a api  use main.py file