import streamlit as st 
import requests

API_URL = 'http://127.0.0.1:8000/predict'

st.title('Vehicle insurance Responce')

st.markdown('Enter the details below')

Gender = st.selectbox('Gender', options=['Male', 'Female'])
Age = st.number_input('Age', min_value=1, max_value=100, value=32)
Driving_License = st.selectbox('Driving_License', options=[1, 0])
Region_Code = st.number_input('Region_Code', min_value=0, max_value=52)
Previously_Insured = st.selectbox('Previously_Insured', options=[1, 0])
Vehicle_Age = st.selectbox('Vehicle_Age', options=['< 1 Year', '1-2 Year', '> 2 Years'])
Vehicle_Damage = st.selectbox('Vehicle_Damage', options=['Yes', 'No'])
Annual_Premium = st.number_input('Annual_Premium', value=12000)
Policy_Sales_Channel = st.number_input('Policy_Sales_Channel', min_value=1, max_value=163)
Vintage = st.number_input('Vintage', min_value=10, max_value=299)


if st.button('Predict the response of the customer'):
    input_data = {
        'Gender': Gender,
        'Age': Age,
        'Driving_License': Driving_License,
        'Region_Code': Region_Code,
        'Previously_Insured': Previously_Insured,
        'Vehicle_Age': Vehicle_Age,
        'Vehicle_Damage': Vehicle_Damage,
        'Annual_Premium': Annual_Premium,
        'Policy_Sales_Channel': Policy_Sales_Channel,
        'Vintage': Vintage
    }

    try: 
        response = requests.post(API_URL, json=input_data)
        if response.status_code == 200:
            result = response.json()
            st.success(f'predicted the custoemr response: **{result["predicted_response"]}**')
        else:
            st.error(f'API ERROR: {response.status_code} - {response.text}')
    except:
        st.error('could not connect to the fastAPI server.')
