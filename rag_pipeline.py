import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from embedder import Embedder
from retriever import Retriever
from data_loader import load_txt, chunk_text

class RAGPipeline:
    def __init__(self):
        self.embedder = Embedder()
        self.tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
        self.model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

        self.retriever = None
        self.chat_history = []

    def build_knowledge_base(self, file_path):
        text = load_txt(file_path)
        chunks = chunk_text(text)

        embeddings = self.embedder.encode(chunks)

        self.retriever = Retriever(embeddings.shape[1])
        self.retriever.build_index(embeddings, chunks)

    def retrieve_context(self, query):
        query_emb = self.embedder.encode([query])
        docs = self.retriever.search(query_emb, k=3)
        return " ".join(docs)

    def generate_answer(self, query):
        context = self.retrieve_context(query)

        history_text = "\n".join(self.chat_history[-4:])

        prompt = f"""
You are a helpful assistant.

Context:
{context}

Chat History:
{history_text}

Question:
{query}

Answer clearly and concisely:
"""

        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True)

        output = self.model.generate(
            **inputs,
            max_length=256
        )

        answer = self.tokenizer.decode(output[0], skip_special_tokens=True)

        self.chat_history.append(f"User: {query}")
        self.chat_history.append(f"Bot: {answer}")

        return answer