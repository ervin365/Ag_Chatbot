import logging

def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("rag_chatbot.log"),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger("RAG_CHATBOT")