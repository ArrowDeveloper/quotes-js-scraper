from bs4 import BeautifulSoup

def ParsePage(htmllist):
    print("Parsing Data...")
    parseddata = []
    for html in htmllist:
        manila = BeautifulSoup(html, "lxml")

        for soup in manila.find_all("div", class_="quote"):
            quote = soup.find("span", class_="text")
            author = soup.find("small", class_="author")
            tag_links = soup.find_all("a", class_="tag")

            tags = [tag.get_text() for tag in tag_links]

            parseddata.append({
                "author": author.get_text() if author else None,
                "quote": quote.get_text() if quote else None,
                "tags": tags
            })

    return parseddata
        

        