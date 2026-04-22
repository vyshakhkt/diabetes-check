import streamlit as st
from PIL import Image
import pickle

#load
model=pickle.load(open("diabetes_model.save","rb"))
scalar=pickle.load(open("diabetes_scaler.save","rb"))
encod=pickle.load(open("diabetics_encoder.save","rb"))
encod1=pickle.load(open("diabetics_encoder1.save","rb"))

#define a function to navigate to the selected page
def navigate_to(page):
    st.session_state.current_page=page

# initialize session state for the current page
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Home'
with st.sidebar:
    st.title("Navigation")
    
    if st.button("Home"):
        navigate_to("Home")

    if st.button("Symptoms"):
        navigate_to("Symptoms")
    
    if st.button("complications"):
        navigate_to("complications")

    if st.button("management and treatment"):
        navigate_to("management and treatment")

    if st.button("Prevention"):
        navigate_to("Prevention")
    
    if st.button("check diabetes"):
        navigate_to("check diabetes")
    
if st.session_state.current_page == "Home":
    st.title('diabetes prediction')
    img = Image.open(r"C:\Users\Hi\Desktop\vyshh projects c\.vscode\sugar baby.jpg")
    st.image(img, width=500)
    st.write()
    st.write("helloooooooooooooooooooooooooooooooooooooooooooooooooiiii")






elif st.session_state.current_page == "check diabetes":
    st.title('diabetics prediction')
    
    Gender=st.radio('gender',['Female','Male'])
    gen=encod.transform([Gender])[0]

    age=st.text_input('age','text here')

    hypertension=st.radio('hypertension',['yes','no'])
    if hypertension=='yes':
        hypertension=1
    else:
        hypertension=0   

    heart_disease=st.radio('heart_disease',['yes','no'])
    if heart_disease=='yes':
        heart_disease=1
    else:
        heart_disease=0

    smoking_history=st.selectbox('smoking_history',['not current','former','no info','current','never','ever'])

    smoke_encod=encod1.transform([smoking_history])[0]


    bmi=st.text_input('BMI','text here')
    HbA1c_level=st.text_input('HbA1c_level','text here')
    bgl=st.text_input('blood glucose level','text here')      

    features=[gen,age,hypertension,heart_disease,smoke_encod,bmi,HbA1c_level,bgl]

    predict=st.button('click')
    if predict:
        pred=model.predict(scalar.transform([features]))

        if pred==1:
            st.header('indcating the presence of diabetes')
        else:
            st.header('no diabetes')