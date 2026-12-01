import requests
import pandas as pd
from io import StringIO
URL = "https://en.wikipedia.org/wiki/List_of_largest_banks"
headers = {
    "User-Agent": "EducationalWebScraper/1.0"
}
response = requests.get(URL, headers=headers)

# print(response.status_code)

#Extract HIML tables and convert them into DataFrames
# response.text : get html content returned by wikipedia
# StringIO() Makes the HTML string behave 
# pd.read_html() finds HTML tables and converts them into DataFrames
tables = pd.read_html(StringIO(response.text))

#Display the first table
df = tables[0]
print(df)

#Pandas needs an Excel-writing engine. We'll use openpyxl.
df.to_excel("largest_banks.xlsx", index=False)
