import streamlit as st
from loader import load_documents_from_folder, split_docs
from rag import get_vectorstore, query_rag
from config import DATA_PATH, CHUNK_SIZE, CHUNK_OVERLAP

st.set_page_config(page_title="RAG Agent - Groq", layout="wide")

st.title("🧠 RAG Agent: Consulta tus documentos")
st.markdown(f"Usando documentos desde: `{DATA_PATH}`")

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = get_vectorstore()

with st.sidebar:
    st.header("⚙️ Administración")
    if st.button("🔄 Reindexar Documentos"):
        with st.spinner("Procesando archivos..."):
            raw_docs = load_documents_from_folder(DATA_PATH)
            if raw_docs:
                chunks = split_docs(raw_docs, CHUNK_SIZE, CHUNK_OVERLAP)
                st.session_state.vectorstore = get_vectorstore(chunks)
                st.success(f"Indexados {len(chunks)} fragmentos.")
            else:
                st.error("No se encontraron documentos en la carpeta /data.")

if st.session_state.vectorstore:
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("¿Qué deseas saber sobre tus documentos?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = query_rag(st.session_state.vectorstore, prompt)
            full_response = response["answer"]
            st.markdown(full_response)
            
            if "context" in response:
                with st.expander("Ver fuentes"):
                    for doc in response["context"]:
                        st.write(f"- {doc['metadata'].get('source', 'Desconocido')}")

        st.session_state.messages.append({"role": "assistant", "content": full_response})
else:
    st.info("👈 Por favor, pulsa en 'Reindexar Documentos' para empezar.")