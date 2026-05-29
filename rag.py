import os
import uuid
import numpy as np
import streamlit as st
from groq import Groq
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
from config import GROQ_API_KEY, MODEL_NAME, EMBEDDINGS_MODEL, DEVICE, PINECONE_API_KEY, PINECONE_INDEX

def get_embedding_model():
    if "embedding_model" not in st.session_state:
        # Forzamos la carga desde archivos locales.
        # El modelo debe haber sido descargado previamente con download_model.py
        st.session_state.embedding_model = SentenceTransformer(
            EMBEDDINGS_MODEL,
            device=DEVICE,
            local_files_only=True # Esto es crucial para evitar llamadas de red
        )
    return st.session_state.embedding_model

@st.cache_resource
def get_groq_client():
    return Groq(api_key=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)

@st.cache_resource
def get_pinecone_client():
    return Pinecone(api_key=pcsk_4ZHucu_DSudvLfHw66N2dcZFYdc3q1setYaqtpymvxq3JkrAmYsAzTgmQiPUrAtdyseCmS)

def get_pinecone_index():
    pc = get_pinecone_client()
    return pc.Index(PINECONE_INDEX)

def get_vectorstore(documents=None):
    index = get_pinecone_index()
    
    if documents:
        model = get_embedding_model()
        texts = [doc["content"] for doc in documents]
        embeddings = model.encode(texts)
        
        vectors = []
        for i, doc in enumerate(documents):
            vectors.append({
                "id": str(uuid.uuid4()),
                "values": embeddings[i].tolist(),
                "metadata": {
                    "content": doc["content"],
                    "source": doc["metadata"].get("source", "Unknown")
                }
            })
        
        # Limpiamos el índice antes de re-indexar (opcional, según tu caso de uso)
        index.delete(delete_all=True)
        index.upsert(vectors=vectors)
        return index
    
    try:
        # Verificamos si el índice es accesible
        index.describe_index_stats()
        return index
    except:
        return None

def query_rag(vectorstore, user_input):
    model = get_embedding_model()
    # 1. Búsqueda Vectorial
    query_embedding = model.encode([user_input]).tolist()[0]
    results = vectorstore.query(vector=query_embedding, top_k=4, include_metadata=True)
    
    relevant_chunks = []
    for match in results['matches']:
        relevant_chunks.append({
            "content": match['metadata']['content'],
            "metadata": {"source": match['metadata']['source']}
        })

    context = "\n\n".join([c["content"] for c in relevant_chunks])
    
    # 2. Prompt Builder
    prompt = f"""Usa exclusivamente la información del contexto para responder. 
Si la respuesta no está en el contexto, indica que no se encuentra en los documentos.

Contexto:
{context}

Pregunta: {user_input}"""

    # 3. Respuesta de Groq
    client = get_groq_client()
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model=MODEL_NAME,
        temperature=0,
    )
    
    return {
        "answer": chat_completion.choices[0].message.content,
        "context": relevant_chunks
    }