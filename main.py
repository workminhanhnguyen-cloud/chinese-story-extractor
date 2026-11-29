import time
import bs4
import pypub
import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def main():
    with requests.Session() as session: 
        session.headers.update(HEADERS)

    book = pypub.Epub(
        "Mandarin Bean Stories - HSK4", 
        creator="Multiple Authors", 
        language="zh",
        )
    
    story_links = collect_stories(session)
    for story_link in story_links:
        chapter = collect_one_story(story_link,session)
        book.add_chapter(chapter)
    book.create("Mandarin Bean Stories - HSK4.epub")


def return_chapter(title, content):
    chapter = pypub.create_chapter_from_text(f"{content}", title = f"{title}")
    return chapter

def collect_stories(session):
    story_links = []
    b = 1
    c = False

    while c == False:
        url = f"https://mandarinbean.com/all-lessons/?jsf=epro-loop-builder&tax=post_tag:12&pagenum={b}"
        response = session.get(url,  timeout = (5, 15))
        response.raise_for_status()
        soup = bs4.BeautifulSoup(response.content, "html.parser")
        soup1 = soup.find_all("div", class_="elementor-element elementor-element-6e1fe7c elementor-widget elementor-widget-theme-post-title elementor-page-title elementor-widget-heading")
        for link in range(len(soup1)):
            soup2 = soup1[link].find_all("a")
            for i in range(len(soup2)):
                story_links.append(soup2[i].get("href"))
        c = bool(soup.find("div", class_="jet-smart-filters-elementor-loop-no-result"))
        b += 1
    return story_links

def collect_one_story(story_link,session):
    story = ""
    url = session.get(story_link, headers = HEADERS, timeout = (5, 15))
    url.raise_for_status()
    soup = bs4.BeautifulSoup(url.content, "html.parser")

    story_content = soup.find("div", class_="elementor-element elementor-element-4064e155 elementor-widget elementor-widget-theme-post-content")
    soup2 = story_content.find_all("p")
    title = soup.find("h2", class_="elementor-heading-title elementor-size-default")
    title = title.find("span", class_="si")
    for i in range (len(soup2)):
        for unwanted in soup2[i].find_all("span", class_="tr"):
            unwanted.decompose()
    for i in range (len(soup2)):
        soup3 = soup2[i].get_text()
        story = story + soup3 + "\n"
    time.sleep(1)
    return return_chapter(title.get_text(), story)

if __name__=="__main__":
    main()