import joblib
import pandas as pd 

MODEL_VERSION = '1.0.0'
with open('models/model_pipe.pkl', 'rb') as f:
    model = joblib.load(f)


def age_group(Age: int) -> str:
    if Age < 30:
        return 'young_adult'
    
    elif Age < 55:
        return 'mid_aged_adult'
    
    else :
        return 'older_adult'

def predict_output(user_input: dict):
    input_df = pd.DataFrame(user_input)
    prediction = model.predict(input_df)[0]
    return prediction
