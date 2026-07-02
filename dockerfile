#step 1:base python image
FROM python:3.11

#set working directory
WORKDIR /app

#copy files
COPY . .

#step 4: install dependencies
RUN pip install fastapi uvicorn scikit-learn joblib numpy

#step 5 run the app
CMD ["uvicorn", "app:app","--host","0.0.0.0","--port","8080"]