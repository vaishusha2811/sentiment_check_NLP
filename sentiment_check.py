
from textblob import TextBlob

def check_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity 
    if polarity > 0:
        return "Positive "
    elif polarity < 0:
        return "Negative "
    else:
        return "Neutral "
    
user_text = input("Enter your text: ")
result = check_sentiment(user_text)
print("Sentiment:", result)
