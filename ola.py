import streamlit as st
import pickle
import numpy as np

with open('stacking.pkl', 'rb') as file:
    stacking_model = pickle.load(file)



st.title(" Driver Churn Prediction System")
st.markdown("Use this to predict whether a driver will leave or not based on their profile data.")
st.markdown("---")


st.subheader("Enter Driver Details")

# details

reporting_date = st.date_input("Reporting Date")
joining_date = st.date_input("Joining date")
city = st.selectbox("City Code",['C20', 'C29', 'C26', 'C22', 'C27', 'C15', 'C10', 'C12', 'C8', 'C16'])
age = st.number_input("Age", min_value=18, max_value=70)
education = st.selectbox("Education Level", ['10+','12+','graduate'])
joining_designation = st.selectbox("Joining Designation",['Fresher','Junior employee','senior employee','manager','senior manager'])
avg_income = st.number_input("Average Monthly Income", min_value=10000)
income_inc_dec = st.radio("Income Increase/Decrease", ['Yes','No'])
total_business_value = st.number_input("Total Business Value", min_value=0.0, max_value=1000000.0, value=50000.0)
rating_driver = st.slider("Rating Driver", 1, 5, 3)
rating_inc_dec = st.radio("Rating Increase/Decrease", ['Yes','No'])

# encoding of city
city=int(city.split('C')[-1])

# encoding of education level
if education=='10+':
    education=0
elif education=='12+':
    education=1
elif education=='graduate':
    education=2 
    
       
# for joining_designation
if joining_designation=='Fresher':
    joining_designation=1
    grade=1
elif joining_designation=='shopkeeper':
    joining_designation=2
    grade=2    
elif joining_designation=='clerk':
    joining_designation=3
    grade=3  
elif joining_designation=='watchmen':
    joining_designation=4
    grade=4    
elif joining_designation=='other':
    joining_designation=5
    grade=5     




if  income_inc_dec=='yes':
    income_inc_dec=1
else:
    income_inc_dec=0    

if  rating_inc_dec=='yes':
    rating_inc_dec=1
else:
    rating_inc_dec=0 




st.markdown("---")
reporting_year=reporting_date.year
reporting_day=reporting_date.month
reporting_month=reporting_date.day
joining_year=joining_date.year
joining_day=joining_date.month
joining_month=joining_date.day

# ------------------ Prediction ------------------
if st.button(" Predict Churn"):
    features = np.array([[ age, city, education, avg_income, joining_designation,
                          grade, total_business_value, rating_driver,
                          income_inc_dec, rating_inc_dec,
                          reporting_year, reporting_day, reporting_month,
                          joining_year, joining_day, joining_month]])

    prediction = stacking_model.predict(features)
    
    if prediction == 1:
        st.error("The driver is **likely to churn**.")
    else:
        st.success("The driver is **likely to stay**.")

