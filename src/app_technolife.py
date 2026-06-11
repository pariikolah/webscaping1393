'''import streamlit as st
from bs4 import BeautifulSoup
import requests
import os

os.makedirs('./src/images',exist_ok=True)
url='https://www.technolife.com/category/mobile/mobile-phone'
respones=requests.get(url)

soup=BeautifulSoup(respones.text,'html.parser')

descriptions=soup.select('section.relative.w-full h2') 
price=soup.select('section.relative.w-full p.text-primary-shade-1')
images=soup.select('section.relative.w-full img')

img_paths=[]

for item  in images:
    img_url='https://www.technolife.com' + item.get('src')

    with open (f'./src/images/img_{i}.png','wb') as file:
        r=requests.get(img_url).content
        file.write(r)
    i+=1   

    st.title("Techno life") 
    st.caption("site forosh mobile")
    st.divider()
    for i in range(min(len(descriptions),len(price),len(img_src))):
        pic1,pic2=st.columns([1,2])

        with pic1:
            st.image(img_src[i],width=100)

        with pic2:
            st.subheader(descriptions[i].get_text())
            st.write(f"price:{price[i].get_text()}")
        st.divider()
                '''