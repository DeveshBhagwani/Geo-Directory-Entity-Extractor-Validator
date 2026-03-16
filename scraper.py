import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://example-directory.com"

def get_soup(url):
    """Fetch page and return BeautifulSoup object."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def get_city_links(state_url):
    """Extract city page links from the state page."""
    soup = get_soup(state_url)

    city_links = []
    for link in soup.select("a.city-link"):
        city_links.append(urljoin(BASE_URL, link.get("href")))

    return city_links


def get_business_links(city_url):
    """Extract business page links from the city page."""
    soup = get_soup(city_url)

    business_links = []
    for link in soup.select("a.business-link"):
        business_links.append(urljoin(BASE_URL, link.get("href")))

    return business_links


def extract_about_text(business_url):
    """Extract unstructured 'About Us' text from business page."""
    soup = get_soup(business_url)

    about_section = soup.select_one("div.about-us")

    if about_section:
        return about_section.get_text(strip=True)

    return None


def traverse_directory(state_url):
    """Traverse State -> City -> Business hierarchy."""
    city_links = get_city_links(state_url)

    all_about_text = []

    for city_url in city_links:
        print(f"Visiting city page: {city_url}")

        business_links = get_business_links(city_url)

        for business_url in business_links:
            print(f"  Visiting business page: {business_url}")

            about_text = extract_about_text(business_url)

            if about_text:
                all_about_text.append({
                    "business_url": business_url,
                    "about_text": about_text
                })

    return all_about_text


if __name__ == "__main__":
    state_page = urljoin(BASE_URL, "/states/california")

    results = traverse_directory(state_page)

    print("\nExtracted About Us Text:")
    for r in results:
        print(r)