from fastapi import FastAPI # it is used in ml , it is uesed to pridict your products clearly 
from pydantic import BaseModel # it enures data is clear and valid 
import joblib # to save and load your ml model
import numpy as np
import pandas as pd # to read/ upload our dataset
from typing import Literal # in dataset for col we have specific values we is const so we use literal

ml = joblib.load("food_model.pkl")
label = joblib.load("label_encoders.pkl")

class inp_data(BaseModel):
    mood : Literal["happy", "sad", "neural", "bored", "energetic", "streesed", "angry", "excited", "tired"]
    time_of_day:Literal["breakfast", "dinner", "lunch", "evening"]
    is_hungry:int # this val are present in o, 1
    prefers_spicy:int 
    diet:Literal["veg", "non-veg", "vegan"]

# create fast api 

app = FastAPI()

@app.get('/')
def root_msg():
    return {"message": "welcome"}

@app.post('/predict') # we can write any name  
def prediction(data:inp_data):
    inputs = pd.DataFrame( [data.dict()])
    encode_columns = ["mood", "time_of_day", "diet"]

    for col in encode_columns:
       
        inputs[col] = label[col].transform(inputs[col])
    res=ml.predict(inputs)
    prd=label["food_prediction"].inverse_transform([res])[0] 
    return {"Predicted_food" :prd} 


