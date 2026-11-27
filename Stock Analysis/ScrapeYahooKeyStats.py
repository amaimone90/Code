# -*- coding: utf-8 -*-
"""
Created on Tue Oct  8 00:57:44 2024

@author: hp
"""

import pandas as pd
import requests
from bs4 import BeautifulSoup

res = requests.get('https://finance.yahoo.com/quote/AMD/key-statistics?p=AMD')
soup = BeautifulSoup(res.content,'lxml')
table = soup.find_all('table')[0]
df = pd.read_html(str(table))[0]

print(df)