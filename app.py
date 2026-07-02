from fastapi import FastAPI
import joblib
app=FastAPI()
model=joblib.load("model_v1.pkl")
@app.post("/predict")
def predict(
    Pclass:int,
    Sex:int,
    Age:float,
    Fare:float
):
    prediction=model.predict(
    [[Pclass,Sex,Age,Fare]]
    )
    return{
        "survived": int(prediction[0])
    }
    joblib.dump(model,"model_v1.pkl")