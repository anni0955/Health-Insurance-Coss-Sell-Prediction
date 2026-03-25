from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Optional
import joblib
import pandas as pd 
import numpy as np 

with open('model_pipe.pkl', 'rb') as f:
    model = joblib.load(f)

app = FastAPI()

def age_group(Age: int) -> str:
    if Age < 30:
        return 'young_adult'
    
    elif Age < 55:
        return 'mid_aged_adult'
    
    else :
        return 'older_adult'

class UserInput(BaseModel):
    id: Optional[int] = None
    Gender: Annotated[str, Field(..., description='Gender of the customer', examples=['Male', 'Female'])]
    Age: Annotated[int, Field(..., description='Age of the customer', gt=0)]
    Driving_License: Annotated[int, Field(..., description='has the customer driving licensce', examples=[1, 0])] 
    Region_Code: Annotated[float, Field(..., description='Add the region code', examples=[42., 8.])]
    Previously_Insured: Annotated[int, Field(..., description='has the cvustomer previously took the insurance', examples=[1, 0])]
    Vehicle_Age: Annotated[str, Field(..., description='age of the vehicle', examples=['< 1 Year', '1-2 Year', '> 2 Years'])]
    Vehicle_Damage: Annotated[str, Field(..., description='is vehicle damaged', examples=['Yes', 'No'])] 
    Annual_Premium: Annotated[float, Field(..., description='Annual premium of the insurace', examples=[12650, 10459])]
    Policy_Sales_Channel: Annotated[float, Field(..., description='policy sales channes', examples=[160, 26])]
    Vintage: Annotated[int, Field(..., description='vintage must be ainteger', gt=0, examples=[12, 75])]  


    


@app.post('/predict')
def predict_response(data: UserInput):
    input_df = pd.DataFrame([{
        'Gender': data.Gender,
        'Age': age_group(data.Age),
        'Driving_License': data.Driving_License,
        'Region_Code': data.Region_Code,
        'Previously_Insured': data.Previously_Insured,
        'Vehicle_Age': data.Vehicle_Age,
        'Vehicle_Damage': data.Vehicle_Damage,
        'Annual_Premium': data.Annual_Premium,
        'Policy_Sales_Channel': data.Policy_Sales_Channel,	
        'Vintage': data.Vintage
    }])

    print(input_df.info())

    prediction = model.predict(input_df)[0]

    return JSONResponse(status_code=200, content={'predicted_response': int(prediction)})
                
        