# main.py
from src.logger import setup_logger
from src.data_fetcher import get_actives_market
from src.model_predictor import predict_from_text
from src.notifier import send_telegram

logger = setup_logger("main")

def run_cycle(test_limit=3):
    logger.info("Bot cycle start")
    markets = get_actives_market(limit=test_limit)
    for m in markets:
        title = m.get("title", "unknown")
        logger.info(f"Analyzing market: {title}")
        prob = predict_from_text(title)
        logger.info(f"Predicted probability for '{title}': {prob}")
        # notify only high probability events (example)
        if prob > 0.75:
            send_telegram(f"High prob detected: {title} -> {round(prob*100)}%")
    logger.info("Bot cycle end")

if __name__ == "__main__":
    run_cycle()
