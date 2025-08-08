import pymongo # used to connect our python to mongodb 
import pandas as pd # is used to stroe data
client = pymongo.MongoClient("mongodb://localhost:27017")

db = client["Food_database"]
collection = db["food"]

# read data 
df = pd.read_csv("food_dataset.csv")

# to push pd to mongo db 
# 1> covert it into dictionary then insert 

res = df.to_dict(orient="records") # arrange them in each row will be record 
collection.insert_many( res)

