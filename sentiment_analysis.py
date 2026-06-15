import os
from azure.ai.textanalytics import TextAnalyticsClient

from azure.core.credentials import AzureKeyCredential

KEY = os.environ.get("AZURE_KEY")

ENDPOINT = "https://sentiment-analysis-lab-shopeju.cognitiveservices.azure.com/"

client = TextAnalyticsClient(endpoint=ENDPOINT, credential=AzureKeyCredential(KEY))

documents = [

    "I absolutely love this product! It works perfectly.",

    "This is the worst experience I have ever had.",

    "It was okay, nothing special but not terrible either.",

    "Amazing quality and super fast delivery!",

    "The battery life is terrible but the screen is beautiful."

]

response = client.analyze_sentiment(documents, show_opinion_mining=True)

for i, doc in enumerate(response):

    print(f"\nReview {i+1}: {documents[i]}")

    print(f"Sentiment: {doc.sentiment.upper()}")

    print(f"Scores - Positive: {doc.confidence_scores.positive:.0%}, Negative: {doc.confidence_scores.negative:.0%}, Neutral: {doc.confidence_scores.neutral:.0%}")

