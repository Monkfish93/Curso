# 🧠 RAG Agent con Streamlit + Groq

Aplicación RAG (Retrieval Augmented Generation) para consultar documentos locales usando la API de Groq.  
Permite indexar archivos desde un directorio y hacer preguntas sobre su contenido mediante un modelo LLM rápido.


## 🚀 Características

- ✅ Interfaz web con Streamlit
- ✅ Soporte multi-formato:
  - PDF
  - DOCX
  - TXT
  - CSV
  - Logs (.log)
  - Scripts (.ps1, .bat, .sh)
- ✅ Indexación desde carpeta local
- ✅ Vector store local
- ✅ Uso de Groq API (alta velocidad)
- ✅ Cacheo de embeddings
- ✅ Reindexación manual
- ✅ Preparado para entornos IT / scripting

---

## 🏗️ Arquitectura

```
📦 rag-groq-streamlit
 ┣ 📂 data/                # Documentos
 ┣ 📂 db/                  # Índice vectorial
 ┣ 📂 app/
 ┃ ┣ main.py              # UI Streamlit
 ┃ ┣ rag.py               # Motor RAG
 ┃ ┣ loader.py            # Carga documentos
 ┃ ┗ config.py
 ┣ requirements.txt
 ┣ .env
 ┗ README.md
```

---

## 🧠 Flujo RAG

1. Lectura de archivos desde `/data`
2. División en fragmentos (chunking)
3. Generación de embeddings
4. Almacenamiento en base vectorial
5. Consulta del usuario
6. Recuperación de contexto relevante
7. Generación de respuesta con Groq

---

## ⚙️ Requisitos

- Python 3.10+
- API Key de Groq

---

## 📦 Instalación

```bash
git clone <repo>
cd rag-groq-streamlit

python -m venv venv

# Windows
# Si usas PowerShell (Recomendado):
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\venv\Scripts\Activate.ps1
# Si usas CMD:
venv\Scripts\activate.bat

# Linux
source venv/bin/activate

pip install -r requirements.txt
```

---

## 🔑 Configuración

Crear `.env`:

```env
GROQ_API_KEY=tu_api_key
MODEL_NAME=llama-3.1-8b-instant
EMBEDDINGS_MODEL=sentence-transformers/all-MiniLM-L6-v2
DATA_PATH=./data
DB_PATH=./db
CHUNK_SIZE=500
CHUNK_OVERLAP=50
```

---

## 📚 Indexación

### Automática
Se genera el índice al arrancar si no existe.


## ▶️ Ejecución

```bash
streamlit run main.py
```

Acceso:
```
http://localhost:8501
```

---

## 💬 Uso

1. Copiar documentos a `/data`
2. Reindexar si es necesario
3. Lanzar preguntas como:
   - "Resumen del documento X"
   - "Errores en los logs"
   - "Qué hace este script"

---

## 🤖 Ejemplo de integración con Groq

```python
from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "system", "content": "Responde usando solo el contexto"},
        {"role": "user", "content": prompt}
    ]
)

print(response.choices[0].message.content)
```

---

## 🧠 Prompt recomendado

```text
Usa exclusivamente la información del contexto.

Si no está la respuesta:
indica claramente que no existe en los documentos.

Contexto:
{context}

Pregunta:
{question}
```

---

## 🔧 Buenas prácticas

- Ajustar CHUNK_SIZE según tipo de archivo
- Evitar logs excesivamente grandes sin filtrar
- Reindexar tras cambios en documentos
- Mantener la carpeta `db/` en almacenamiento rápido

---

## 📊 Escalabilidad

Para 100–1000 documentos:

- ✔️ FAISS recomendado
- ✔️ Uso moderado de RAM
- ✔️ CPU suficiente (sin GPU)

---

## 🐳 Docker (opcional)

```dockerfile
FROM python:3.11

WORKDIR /app
COPY . .

RUN pip install -r requirements.txt

CMD ["streamlit", "run", "main.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

---

## 🔒 Seguridad

- No subir `.env` al repositorio
- Filtrar documentos sensibles
- Limitar acceso a la app en producción

---

## 🧪 Mejoras futuras

- Multiusuario
- Autenticación
- Indexación incremental automática
- Soporte NAS / SharePoint
- Búsqueda híbrida (BM25 + embeddings)

---

## 📌 Casos de uso

- Logs de sistemas
- Documentación interna
- Procedimientos IT
- Scripts y automatización

---

## 📜 Licencia

MIT
