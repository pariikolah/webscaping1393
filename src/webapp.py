#import requests
#from bs4 import BeautifulSoup

#url='https://www.python.org/'
#respones = requests.get(url)

#soup=BeautifulSoup(respones.text,'html.parser')

#print(soup)
#latest_news_item=soup.find_all('div',attrs={'class':"medium-widget blog-widget"})
#print('len:',len(latest_news_item))
#print(latest_news_item)

#titles=latest_news_item[0].find_all('a')
#print(title)

#   print(title.get_text())
  #  print(title.get('href'))
   # print('-'*50)
#datetime=latest_news_item[0].find_all('time')
#for time in datetime:
 #   print(time.get_text())
#titles_event=soup.select('div.medium-widget.event-widget.last ul.menu a') 
#titles_time=soup.select('div.medium-widget event-widget last ul.menu time')
#for i in range(len(titles_event)):
#    print(titles_event[i].get_text())
#    print(titles_time[i].get_text())
#    print('-'*30) 


