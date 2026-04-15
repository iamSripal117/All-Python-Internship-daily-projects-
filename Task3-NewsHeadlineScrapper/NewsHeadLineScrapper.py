import requests
from bs4 import BeautifulSoup

def scrape_headlines(url, output_file="headlines.txt"):
    try:
        # Step 1: Fetch HTML
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # check for errors

        # Step 2: Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Step 3: Extract headlines (adjust tag depending on site)
        headlines = []
        for h in soup.find_all(["h2", "h3"], limit=20):  # limit for demo
            text = h.get_text(strip=True)
            if text:
                headlines.append(text)

        # Step 4: Save to file
        with open(output_file, "w", encoding="utf-8") as f:
            for line in headlines:
                f.write(line + "\n")

        print(f"✅ Scraped {len(headlines)} headlines and saved to {output_file}")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    scrape_headlines("https://www.bbc.com/news")
    # scrape_headlines("https://tv9telugu.com/sports/cricket-news/series/ipl")
    # scrape_headlines("https://tv9telugu.com/entertainment")




