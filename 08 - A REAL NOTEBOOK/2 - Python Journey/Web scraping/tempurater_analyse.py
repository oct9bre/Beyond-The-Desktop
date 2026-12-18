#%%
import requests as re
from bs4 import BeautifulSoup
import time

def get_response(url):
    headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate',
    'Connection': 'keep-alive',}

    return re.get(url,headers=headers)

#%%
url='https://en.wikipedia.org/wiki/List_of_cities_by_average_temperature'

response=get_response(url)
soup=BeautifulSoup(response.text,'html.parser')
table=soup.find('table',class_='wikitable')

#%%
rows=soup.find_all('tr')#give all the table
rows_list=[]
for r in rows:
    clean_row=r.text.replace("\n","")
    rows_list.append(clean_row)
    


cells=soup.find_all('td')
cells_list=[]
for c in cells:
    clean_cells=c.text.replace("\n","")
    cells_list.append(clean_cells)  
#%%
collumn=soup.find_all('th')
coll_list=[]
for coll in collumn:
    clean_coll=coll.text.replace("\n","")
    coll_list.append(clean_coll)


#%%
for info in enumerate(cells_list):
    pass

