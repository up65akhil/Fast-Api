from fastapi import FastAPI
import pandas  as pd
from fastapi.responses import JSONResponse 
from schema.userinput import uservalidate
import pickle
app = FastAPI()

with open('model/hypertention.pkl', 'rb')as f:
     model = pickle.load(f)  

@app.get('/home')
def home():
     return {'message':'welcome to predict the posibility of hypertension prediction'}

@app.get('/health')
def health():
     return {
          'status' : 'OK'
     }


@app.post('/predict')
def about(patient: uservalidate ):
     map_binary = {'Yes': 1, 'No': 0}
     map_smoking = {'Smoker': 1, 'Non-Smoker': 0}
     map_exercise = {'Low': 0, 'Moderate': 1, 'High': 2}
     map_bp = {'Normal': 0, 'Prehypertension': 1, 'Hypertension': 2}
     map_meds = {'ACE Inhibitor': 0, 'Beta Blocker': 1, 'Diuretic': 2, 'Other': 3}
     data = pd.DataFrame([{
          'Age': patient.Age,
        'Salt_Intake': patient.Salt_Intake,
        'Stress_Score': patient.Stress_Score,
        'Sleep_Duration': patient.Sleep_Duration,
        'BMI': patient.BMI,
        'Family_History': map_binary[patient.Family_History],  
        'Smoking_Status': map_smoking[patient.Smoking_Status],
        'bp_History': map_bp[patient.BP_History],
        'medication': map_meds[patient.Medication],
        'exercise_Level': map_exercise[patient.Exercise_Level]  
     }])
     data = data[model.feature_names_in_]

     prediction=model.predict(data)[0] 
     if prediction == 1:
          predicted = 'Yes, Person have chance of Hypertension'
     else:
          predicted =  'No, Person have no chance of Hypertension'       
           
       

     return JSONResponse(status_code = 201 , content =  str(predicted) )
     

