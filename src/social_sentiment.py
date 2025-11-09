import pandas as pd
import numpy as np
from textblob import TextBlob
import requests
from datetime import datetime

class CrimeSentimentAnalyzer:
    def __init__(self):
        self.crime_keywords = [
            'crime', 'theft', 'robbery', 'murder', 'assault', 'fraud',
            'violence', 'safety', 'police', 'security', 'danger'
        ]
    
    def analyze_sentiment(self, text):
        blob = TextBlob(text)
        sentiment = blob.sentiment.polarity
        
        if sentiment > 0.1:
            return 'POSITIVE'
        elif sentiment < -0.1:
            return 'NEGATIVE'
        else:
            return 'NEUTRAL'
    
    def simulate_social_data(self, area):
        # Simulate social media posts about crime
        sample_posts = [
            f"Crime rates in {area} are concerning lately",
            f"Feel unsafe walking in {area} at night",
            f"Police response in {area} has improved",
            f"New security measures in {area} are working",
            f"Theft incidents increasing in {area}",
            f"Community watch program in {area} is effective"
        ]
        
        social_data = []
        for post in sample_posts:
            sentiment = self.analyze_sentiment(post)
            social_data.append({
                'area': area,
                'post': post,
                'sentiment': sentiment,
                'timestamp': datetime.now(),
                'engagement': np.random.randint(10, 1000)
            })
        
        return social_data
    
    def get_area_sentiment_score(self, area):
        social_data = self.simulate_social_data(area)
        
        sentiments = [post['sentiment'] for post in social_data]
        positive_count = sentiments.count('POSITIVE')
        negative_count = sentiments.count('NEGATIVE')
        
        if negative_count > positive_count:
            return 'HIGH_CONCERN'
        elif positive_count > negative_count:
            return 'LOW_CONCERN'
        else:
            return 'MODERATE_CONCERN'
    
    def generate_sentiment_report(self, areas):
        report = {}
        for area in areas:
            sentiment_score = self.get_area_sentiment_score(area)
            social_data = self.simulate_social_data(area)
            
            report[area] = {
                'sentiment_score': sentiment_score,
                'total_posts': len(social_data),
                'negative_posts': len([p for p in social_data if p['sentiment'] == 'NEGATIVE']),
                'trending_concerns': ['safety', 'theft', 'police response']
            }
        
        return report

if __name__ == "__main__":
    analyzer = CrimeSentimentAnalyzer()
    
    areas = ['Delhi', 'Mumbai', 'Bangalore']
    report = analyzer.generate_sentiment_report(areas)
    
    print("Social Media Sentiment Analysis:")
    for area, data in report.items():
        print(f"{area}: {data['sentiment_score']} - {data['negative_posts']} negative posts")