import streamlit as st
import requests
from bs4 import BeautifulSoup
import os

st.title(" فروشگاه تکنولایف")
if not os.path.exists('./images/mobiles'):
    os.makedirs('./images/mobiles')

url = 'https://www.technolife.com/category/mobile/mobile-phone'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

 
descriptions = soup.select('section.relative.w-full h2')
prices = soup.select('section.relative.w-full p.text-primary-shade-1')
images = soup.select('section.relative.w-full img')

 
titles_list = [item.get_text() for item in descriptions]
prices_list = [item.get_text() for item in prices]


i = 0
for item in images:
    img_url = 'https://www.technolife.com' + item.get('src')
    with open(f'./images/mobiles/img_{i}.png', 'wb') as file:
        r = requests.get(img_url).content
        file.write(r)
    i += 1


for j in range(len(titles_list)):
    st.image(f'./images/mobiles/img_{j}.png')
    st.write(f"{titles_list[j]}")
    st.write(f" {prices_list[j]}")
    st.divider()