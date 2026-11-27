
!pip install -q streamlit


import pandas as pd

import plotly.express as px

import streamlit as st

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config( layout='wide')

df = pd.read_csv('/content/vacinacao_limpo.csv')

st.set_page_config(page_title = 'Dados de vacinação')


df['date'] = pd.to_datetime(df['date'])
df.info()

colunas_numericas = ['total_vaccinations', 'people_fully_vaccinated' , 'daily_vaccinations']

from IPython.core import error
for i in colunas_numericas:
  df[i] = pd.to_numeric(df[i], errors='coerce')


df['location'].unique()

df['location'] = df['location'].str.upper()
df['location'].unique()

df['location'] = df['location'].str.replace('BRAZIL','BRASIL')
df['location'].unique()

df['location'] = df['location'].str.strip()

df['location'].unique()


fig3a = px.line(df, x = 'date', y = 'total_vaccinations',
               color='location', title = 'Total de vacinações')
fig3a.update_layout(xaxis_title = 'Data', yaxis_title='N° de vacinações')
fig3a.show()


filtro3b = df.query('(location == "BRASIL" or location == "UNITED STATES" or location == "INDIA")')

filtro3b.head()

fig3b = px.pie(filtro3b, values = "people_fully_vaccinated", names = "location",
              title = "Pessoas totalmente vacinadas - Brasil x índia x EUA")
fig3b.show()


filtro3c = df.query('(location == "ASIA" or location == "CHINA")')

fig3c = px.histogram(filtro3c, x = 'date', y = 'daily_vaccinations',
               color='location', title = 'Vacinações diárias - China e Asia')

fig3c.update_layout(xaxis_title = 'Data', yaxis_title='N° vacinação diária')


!pip install -q streamlit

import pandas as pd
import plotly.express as px
import streamlit as st

st.plotly_chart(fig3a, use_container_width=True)
st.plotly_chart(fig3b, use_container_width=True)
st.plotly_chart(fig3c, use_container_width=True)
