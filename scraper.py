import requests
from bs4 import BeautifulSoup as bs
def get_table_data():
    url = https://github.com/seeunpark907/my-first-repo.git

response = requests.get(url)
soup = bs(response.text, "lxml")
rows = soup.select("tbody tr")
for row in rows:
tds = row.select("d"
print("이름:{tds[0].text}, 나이:{tds[1].text}")

if_name__ == "__main__"
get_table_data()
