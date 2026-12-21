
import requests
from bs4 import BeautifulSoup
import json

# Website URL
url = "https://quotes.toscrape.com/"

# Send HTTP request
try:
    response = requests.get(url, timeout=10)

    # Check website response
    response.raise_for_status()

    # Read HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract quotes
    quotes_data = []

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text

        quotes_data.append({
            "quote": text,
            "author": author
        })

    # Display extracted data
    print("\n--- SCRAPED QUOTES ---")

    for item in quotes_data:
        print("Quote:", item["quote"])
        print("Author:", item["author"])
        print()

    # Save data into JSON file
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(quotes_data, file, indent=4, ensure_ascii=False)

    # Save data into text file
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for item in quotes_data:
            file.write("Quote: " + item["quote"] + "\n")
            file.write("Author: " + item["author"] + "\n")
            file.write("-" * 40 + "\n")

    print("Data saved successfully!")
    print("Files created: quotes.json and quotes.txt")

except requests.exceptions.RequestException as e:
    print("Website connection error:", e)

except Exception as e:
    print("An error occurred:", e)
