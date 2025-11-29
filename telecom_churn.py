import streamlit as st
from PIL import Image
import joblib

st.title("Telecom Customer Churn Prediction📈")
st.header('Data Analysis')
st.subheader('Data Description')
st.write('Customer churn Data represents the details of Telecom Customers who churn.')
st.image(Image.open('customer_churn.png'))


Age = st.number_input("Enter the age")
Gender_input = st.radio("Select your gender", ('Male', 'Female'))
Tenure = st.number_input("Enter the tenure")
MonthlyCharge = st.number_input("Enter MonthlyCharge")
ContractType = st.radio("Select your ContractType", ('Month-to-Month','One-Year','Two-Year'))
InternetService = st.radio("Select your InternetService", ('Fiber Optic','DSL','No Internet'))
TotalCharges = st.number_input("Enter TotalCharges")
TechSupport	 = st.radio("Select TechSupport", ('Yes', 'No'))



rf = joblib.load("rf.pkl")  
leg = joblib.load("leg.pkl")  
lec = joblib.load("lec.pkl") 
lei = joblib.load("lei.pkl") 
let = joblib.load("let.pkl") 
lech = joblib.load("lech.pkl") 
scaler = joblib.load("scaler.pkl")  



# if st.button('Predict'):
#     # Encoding and transforming inputs
if st.button('Predict'):
    # Encoding and transforming inputs
    try:
        Gender = leg.transform([Gender_input])  # Transform the user input for 'Gender' into numeric value
        ContractType = lec.transform([ContractType])  # Transform the 'ContractType' input into numeric value
        InternetService = lei.transform([InternetService])  # Transform the 'InternetService' input into numeric 
        TechSupport = lech.transform([TechSupport])  # Transform the 'TechSupport' input into numeric value

        # Prepare the input for the model prediction
        input_features = [[Age,Gender[0],Tenure,MonthlyCharge,ContractType[0],InternetService[0],TotalCharges,TechSupport[0]]]

        # Scaling the features
        scaled_input = scaler.transform(input_features)

        # Predict using the model
        prediction = rf.predict(scaled_input)

        # Display prediction result
        if prediction[0] == 1:
            st.write("Prediction: Yes")
        else:
            st.write("Prediction: No")
    except Exception as e:
            st.error(f"Error in prediction: {e}")