from bs4 import *
import requests
import csv

#aws = requests.get("https://www.amazon.com/gp/cart/view.html?ref_=nav_cart")
#soup = BeautifulSoup(aws.text, "html.parser")

#pics = soup.find_all("img", attrs={"class":"sc-product-image"})
#disc = soup.find_all("span", attrs={"class":"a-turncate-cut"})
"""
file = open("pis_and_words.csv","w")
writer = csv.writer(file)
writer.writerow(["PICTURES", "DISCRIPTIONS"])

for img, word in zip(pics, disc):
    print(img.text +".."+ word.text)
    writer.writerow([img.text, word.text])
file.close()
"""


aws = requests.get("https://search.yahoo.com/search?fr=mcafee&type=E210US1451G0&p=B0CVL1K7DX")
soup = BeautifulSoup(aws.text, "html.parser")

pics = soup.find_all("img", attrs={"class": "s-img"})
file = open("pis.csv","w")
writer = csv.writer(file)
writer.writerow(["PICTURES"])

for img in pics:
    print(img.text)
    writer.writerow(img.text)
file.close()
print(aws.text)