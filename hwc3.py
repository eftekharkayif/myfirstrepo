import requests
from bs4 import BeautifulSoup
import pandas as pd
# URL
url = "https://www.goodreads.com/quotes"

# Send request
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all quote blocks
quote_blocks = soup.find_all("div", class_="quote")

# Dictionary to store data
quotes_data = {
    "Quote": [],
    "Author": [],
    "Likes": []
}

# Extract data
for quote in quote_blocks:
    try:
        # Quote text
        quote_text = quote.find("div", class_="quoteText").get_text(strip=True)

        # Author
        author = quote.find("span", class_="authorOrTitle").get_text(strip=True)

        # Likes
        likes = quote.find("a", class_="smallText").get_text(strip=True)

        # Store in dictionary
        quotes_data["Quote"].append(quote_text)
        quotes_data["Author"].append(author)
        quotes_data["Likes"].append(likes)

    except Exception as e:
        print("Error:", e)

# Print dictionary
print(quotes_data)

# Create DataFrame
df = pd.DataFrame(quotes_data)

# Save as CSV
df.to_csv("goodreads_quotes.csv", index=False)

print("\nCSV file created successfully!")
print(df.head())