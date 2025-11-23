import nltk
nltk.download('vader_lexicon')

import pandas as pd
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')

df = pd.read_excel("Assignment 2 text.xlsx", sheet_name="Sheet1")
df['review'] = df['review'].fillna('').astype(str)

sid = SentimentIntensityAnalyzer()

results = []
for idx, row in df.iterrows():
    text = row['review']
    scores = sid.polarity_scores(text)
    scores['id'] = row['id']
    scores['review'] = text
    scores['label'] = row['label']
    results.append(scores)

vader_df = pd.DataFrame(results)

vader_df.to_csv("VADER_Sentiment_Results.csv", index=False)
print("✅")


