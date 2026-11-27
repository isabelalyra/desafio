import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config( layout='wide')

df = pd.read_csv('vacinacao_corrigido.csv')

st.set_page_config(page_title = 'Dados de vacinação')


df['date'] = pd.to_datetime(df['date'])

colunas_numericas = ['total_vaccinations', 'people_fully_vaccinated' , 'daily_vaccinations']

for i in colunas_numericas:
  df[i] = pd.to_numeric(df[i], errors='coerce')

df['location'] = df['location'].str.upper()

df['location'] = df['location'].str.replace('BRAZIL','BRASIL')

df['location'] = df['location'].str.strip()


fig3a = px.line(df, x = 'date', y = 'total_vaccinations',
               color='location', title = 'Total de vacinações')
fig3a.update_layout(xaxis_title = 'Data', yaxis_title='N° de vacinações')
fig3a.show()


filtro3b = df.query('(location == "BRASIL" or location == "UNITED STATES" or location == "INDIA")')


fig3b = px.pie(filtro3b, values = "people_fully_vaccinated", names = "location",
              title = "Pessoas totalmente vacinadas - Brasil x índia x EUA")
fig3b.show()


filtro3c = df.query('(location == "ASIA" or location == "CHINA")')

fig3c = px.histogram(filtro3c, x = 'date', y = 'daily_vaccinations',
               color='location', title = 'Vacinações diárias - China e Asia')

fig3c.update_layout(xaxis_title = 'Data', yaxis_title='N° vacinação diária')


st.plotly_chart(fig3a, use_container_width=True)
st.plotly_chart(fig3b, use_container_width=True)
st.plotly_chart(fig3c, use_container_width=True)
