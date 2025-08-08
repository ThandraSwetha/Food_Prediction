import streamlit as st 
import pymongo 
import requests

client = pymongo.MongoClient("mongodb://localhost:27017")

db = client["Food_database"]
collection = db["Users"]
collect = db["login"]

st.markdown(
    """
    <style>
    /* Apply to the whole app including sidebar */
    .stApp {
        background-image: url("https://wallpapercave.com/wp/wp2023736.png");
        background-size: cover;
        background-repeat: no-repeat;
        background-position: center;
        background-attachment: fixed;
    }

    /* Make sidebar background transparent so it doesn't block the background image */
    section[data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.0);
    }

    /* Optional: make main container transparent too */
    .block-container {
        background-color: rgba(255, 255, 255, 0.0);
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🥯Food Prediction🍌🍩")
selcting = st.sidebar.selectbox("Page Navigate", ["Registeration Page", "Pridection Page"])

if (selcting == "Registeration Page"):
    st.header("New Registeration")
    a = st.text_input("Username")
    b = st.text_input("Password ", type = "password") # get eye symbol  
    btt = st.button("Register")
    list_mem = []
    if btt:
        # connect to db 
        # collection.insert_one({
        #     "Username" : a ,
        #     "Password": b
        # })
        if a !="" and b !="":
            
            collection.insert_one( {
                "Username" : a, 
                "Password":b

            })
            if (collection.find_one({
                 "Username" : a, 
                "Password":b

            })):
                st.write("You are all ready registerd!!")
            else:
                st.success("Successfully Registerd!!")
elif(selcting == "Pridection Page"):
            st.title("Login")
            u1 = st.text_input("Username: ")
            pw = st.text_input("Password: ",type = "password")
            if (u1!="" and pw != ""):
                if(collection.find_one( {
                    "Username" : u1 ,
                    "Password" : pw
                }) is not None):
                    st.markdown("---------------------")
                    st.header(f"Hi {u1} Predict Your Food Preference")
                    mood = st.selectbox("Mood : ",["happy", "sad", "neural", "bored", "energetic", "streesed", "angry", "excited", "tired"])
                    time_of_day = st.selectbox("Time_Of_Day",["breakfast", "dinner", "lunch", "evening"])
                    diet = st.selectbox("Choose your deit",["veg", "non-veg", "vegan"])
                    is_hungry = st.checkbox("Are You Hungry >>")
                    ps = st.checkbox("Prefer Spicy ")

                    if (st.button("Predict the Food")):
                         # Step 1: Prepare the JSON payload
                        data = {
                                "mood" : mood ,
                                "time_of_day" : time_of_day,
                                "is_hungry" : is_hungry, 
                                "prefers_spicy": ps, 
                                "diet" : diet
                                }

                        # Step 2: Send to FastAPI and get predicted food
                        try:
                            res = requests.post("http://127.0.0.1:8000/predict", json = data)
                            result = res.json()
                            mam = result["Predicted_food"]

                        # Step 3: Show it on screen
                            st.write("Predicted Food :", mam)

                        # ✅ Step 4: Store Username and Predicted Food in 'login' collection
                            collect.insert_one({
                                        "Username": u1,
                                        "Food": mam
                                                })

                        except Exception as e:
                            st.error(f"Prediction API Error: {e}")

            #              data = {
            #                  "mood" : mood ,
            #                  "time_of_day" : time_of_day,
            #                   "is_hungry" : is_hungry, 
            #                    "prefers_spicy": ps, 
            #                     "diet" : diet
            #              }
            #              res = requests.post("http://127.0.0.1:8000/predict", json = data)
            #              result = res.json()
            #              mam = result["Predicted_food"]
            #              st.write("Predicted Food :",mam)
            #             #  d = {}
            #             #  d[u1] = mam
                       
            #              collect.insert_one( {
            #                   "Username" : u1, 
            #                   "Food" : mam
            #              })
            
            # for i in collect.find():
            #     st.write(i)
 
else:
    st.error("Enter the Proper username and Password")



     

        
        