import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
<<<<<<< HEAD
import mlflow
##mlflow.set_tracking_uri("http://127.0.0.1:5000")
=======

>>>>>>> 6331e8aaa6bc9c65b7116af7b1e1d69e2e3d210d
#load data set
df=pd.read_csv("train.csv")
#keep only required columns
df=df[
[
    "Survived",
    "Pclass",
    "Sex",
    "Age",
    "Fare"
]
]
#remove missing values
df=df.dropna()
#convert text to numbers
df["Sex"]=df["Sex"].map({
    "male":0,
    "female":1
})
#features
X=df.drop("Survived",axis=1)
#target
y=df["Survived"]
#train-test-split
X_train , X_test , y_train , y_test =train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
with mlflow.start_run():
    n_estimators=10
    #create a model
    model=RandomForestClassifier(
        n_estimators=5,
        random_state=43
    )
    #trainmodel
    model.fit(
        X_train,
        y_train
    )
    #make predictions
    y_pred=model.predict(X_test)
    #check accuracy
    accu=accuracy_score(
        y_test,
        y_pred
    )
    mlflow.log_param("n_estimators",n_estimators)
    mlflow.log_metric("accuracy",accu)

    print("Accuracy=",accu)

    # Save Model
    joblib.dump(model, "model_v1.pkl")

    print("Model Saved Successfully!")
