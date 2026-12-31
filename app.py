import streamlit as st
import pickle
import numpy as np
import pandas as pd

# import the model
pipe = pickle.load(open('pipe.pkl','rb'))
df = pickle.load(open('df.pkl','rb'))

st.title("Laptop Predictor")

# brand
company = st.selectbox('Brand',df['Company'].unique())

# type of laptop
type = st.selectbox('Type',df['TypeName'].unique())

# Ram
ram = st.selectbox('RAM(in GB)',[2,4,6,8,12,16,24,32,64])

# weight
weight = st.number_input('Weight of the Laptop')

# Touchscreen
touchscreen = st.selectbox('Touchscreen',['No','Yes'])

# IPS
ips = st.selectbox('IPS',['No','Yes'])

# screen size
screen_size = st.slider('Scrensize in inches', 10.0, 18.0, 13.0)

# resolution
resolution = st.selectbox('Screen Resolution',['1920x1080','1366x768','1600x900','3840x2160','3200x1800','2880x1800','2560x1600','2560x1440','2304x1440'])

#cpu
cpu = st.selectbox('CPU',df['Cpu brand'].unique())

gpu = st.selectbox('GPU',df['Gpu brand'].unique())

opsys = st.selectbox('OS',df['OpSys'].unique())

if st.button('Predict Price'):
    # query
    ppi = None
    if touchscreen == 'Yes':
        touchscreen = 1
    else:
        touchscreen = 0

    if ips == 'Yes':
        ips = 1
    else:
        ips = 0

    X_res = int(resolution.split('x')[0])
    Y_res = int(resolution.split('x')[1])
    ppi = ((X_res**2) + (Y_res**2))**0.5/screen_size
    # column names and order must match the data the model was trained on
    query = pd.DataFrame([{
        'Company': company, 'TypeName': type, 'Inches': screen_size, 'Ram': ram,
        'OpSys': opsys, 'Weight': weight, 'Touchscreen': touchscreen, 'Ips': ips,
        'ppi': ppi, 'Cpu brand': cpu, 'Gpu brand': gpu,
        'os': df.loc[df['OpSys'] == opsys, 'os'].iloc[0],
    }])

    st.title("The predicted price of this configuration is " + str(int(np.exp(pipe.predict(query)[0]))))

