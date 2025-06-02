import requests
from sent_email import send_mail

topic = "tesla"

api_key = 'f69306098d63418aa6963925f06593fd'

url = (f"https://newsapi.org/v2/everything?q={topic}&from=2025-05-02&"
       "sortBy=publishedAt&apiKey=f69306098d63418aa6963925f06593fd"
       "&language=en")

# Make a request
request = requests.get(url)

# Getting data with dictionary
content = request.json()

# Printing the article titles and description
body = ""
for article in content["articles"][:10]:
    title = article['title']
    description = article["description"]
    if title is not None and description is not None:
        url = article["url"]
        body += title + "\n\n" + description + "\n\n" + url + 4 * "\n"

body = "Subject: Daily News" + "\n\n" + body
body = body.encode("utf-8")

send_mail(body)


