from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from models.predict import predict_output, model, MODEL_VERSION, age_group

app = FastAPI()


@app.get('/')
def home():
    return {'message': 'Welcoe to the customers response predictor API for the insurence'}  

@app.get('/health')
def health_check():
    return {
        'status': 'OK',
        'version': MODEL_VERSION,
        'model_loaded': model is not None
    }

@app.post('/predict')
def predict_response(data: UserInput):
    user_input = [{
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
    }]

    try:
        prediction = predict_output(user_input)

        return JSONResponse(status_code=200, content={'predicted_response': int(prediction)})
    
    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))
                
        