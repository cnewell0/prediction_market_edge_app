import json
import logging
from typing import Dict, Any
from openai import OpenAI
from src.nlp.base import NLPClient
from src.config.settings import settings

class OpenAIClient(NLPClient):
    def __init__(self):
        if not settings.openai_api_key:
            logging.warning("OpenAI API Key not found. NLP features will fail.")
            self.client = None
        else:
            self.client = OpenAI(api_key=settings.openai_api_key)

    def analyze_text(self, text: str) -> Dict[str, Any]:
        if not self.client:
            return {
                "summary": "NLP Unavailable",
                "tickers": [],
                "sentiment_score": 0.0,
                "relevance_score": 0.0
            }

        prompt = f"""
        Analyze the following news text for a prediction market trading bot.
        
        Text: "{text[:4000]}"
        
        Extract the following fields in JSON format:
        - summary: A one-sentence summary of the probabilistic claim or event.
        - tickers: A list of relevant stock/crypto/asset tickers (e.g. ["BTC", "NVDA", "FED"]).
        - sentiment_score: A float between -1.0 (Negative) and 1.0 (Positive).
        - relevance_score: A float between 0.0 (Irrelevant) and 1.0 (Highly Relevant to tradable markets).
        
        Return ONLY valid JSON.
        """

        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview", # Or gpt-3.5-turbo for cost
                messages=[
                    {"role": "system", "content": "You are a financial news analyst helper."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content
            data = json.loads(content)
            
            return {
                "summary": data.get("summary", ""),
                "tickers": data.get("tickers", []),
                "sentiment_score": float(data.get("sentiment_score", 0.0)),
                "relevance_score": float(data.get("relevance_score", 0.0))
            }
        except Exception as e:
            logging.error(f"OpenAI analysis failed: {e}")
            return {
                "summary": "Error parsing",
                "tickers": [],
                "sentiment_score": 0.0,
                "relevance_score": 0.0
            }
