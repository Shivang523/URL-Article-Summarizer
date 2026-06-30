import requests
from bs4 import BeautifulSoup
from nltk.tokenize import sent_tokenize

def get_article(url):
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text(separator=" ", strip=True)
        text = " ".join(text.split())
        
        
        return text
    except:
        return None

def summarize_text(text):

    sentences = sent_tokenize(text)

    summary = ""

    for i in range(len(sentences)):

        if i % 4 == 0:
            summary = summary + sentences[i] + " "

    return summary