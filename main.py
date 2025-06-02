import requests
from sent_email import send_mail


api_key = 'f69306098d63418aa6963925f06593fd'

url = ("https://newsapi.org/v2/everything?q=tesla&from=2025-05-02&"
       "sortBy=publishedAt&apiKey=f69306098d63418aa6963925f06593fd")

# Make a request
request = requests.get(url)

# Getting data with dictionary
content = request.json()

# Printing the article titles and description
body = ""
for article in content["articles"]:
    title = article['title']
    if title is not None:
        description = article["description"]
        body += title + "\n" + description + 2*"\n"

body = body.encode("utf-8")

send_mail(body)



