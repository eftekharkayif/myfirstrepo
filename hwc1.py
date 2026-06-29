from bs4 import BeautifulSoup
import requests

url = "https://www.example.com/"
response = requests.get(url)
soup= BeautifulSoup(response.text,"html.parser")

print("Title:")
print(soup.title)
print("\nH1:")
print(soup.h1)
print("\nParagraph:")
print(soup.p)
print("\nFormated html:")
print(soup.prettify())
print("\nH! text:")
print(soup.h1.text)
print("\nParagraph text:")
print(soup.p.text)
