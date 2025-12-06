# nlp_engine.py
from transformers import pipeline
from preprocess import preprocess_text
from db import SentimentDatabase
import torch


class SentimentEngine:
    def __init__(self):
        print("Loading pre-trained model...")

        vietnamese_model = "wonrax/phobert-base-vietnamese-sentiment"

        # Cấu hình GPU/CPU
        device_id = 0 if torch.cuda.is_available() else -1

        self.classifier = pipeline(
            "sentiment-analysis",
            model=vietnamese_model,
            tokenizer=vietnamese_model,
            device=device_id
        )
        print("Model loaded.")
        self.db = SentimentDatabase()

    def classify(self, text: str):
        if not text or text.strip() == "":
            return {"error": "Input is empty"}

        # Preprocess
        clean_text = preprocess_text(text)

        try:
            raw = self.classifier(clean_text)[0]
        except Exception as e:
            return {"error": f"Model error: {str(e)}"}

        raw_label = raw["label"]
        score = float(raw["score"])

        # 2. ÁNH XẠ NHÃN CHO MODEL wonrax/phobert-base-vietnamese-sentiment
        # Nhãn của model này là NEG, NEU, POS

        sentiment = "NEUTRAL"  # Mặc định

        if raw_label == "NEG":
            sentiment = "NEGATIVE"
        elif raw_label == "NEU":
            sentiment = "NEUTRAL"
        elif raw_label == "POS":
            sentiment = "POSITIVE"

        # 3. KIỂM TRA NGƯỠNG ĐIỂM
        # Nếu score < 0.8, chuyển về NEUTRAL. (Ngưỡng 0.8 giúp đảm bảo độ tin cậy)
        if score < 0.8:
            sentiment = "NEUTRAL"

        # Save to database
        self.db.save(text, clean_text, sentiment, score)

        return {
            "text": text,
            "clean_text": clean_text,
            "sentiment": sentiment,
            "score": round(score, 4)
        }