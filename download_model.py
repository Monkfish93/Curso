import os
# Importamos la configuración para asegurar que descargamos el modelo correcto definido en el .env
from config import EMBEDDINGS_MODEL

# IMPORTANTE: Desactivamos el modo offline solo para este script de descarga
os.environ["HF_HUB_OFFLINE"] = "0"
os.environ["TRANSFORMERS_OFFLINE"] = "0"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "0"

from sentence_transformers import SentenceTransformer

def run_download():
    print(f"📥 Preparando la descarga del modelo: {EMBEDDINGS_MODEL}")
    try:
        # Al instanciar el modelo aquí, se descargará en la carpeta .cache de tu usuario
        model = SentenceTransformer(EMBEDDINGS_MODEL)
        print("✅ El modelo se ha descargado y verificado correctamente en el caché local.")
        print("Ya puedes cerrar este script y ejecutar 'streamlit run main.py'.")
    except Exception as e:
        print(f"❌ Error durante la descarga: {e}")
        print("Verifica tu conexión a internet o la configuración de red/proxy.")

if __name__ == "__main__":
    run_download()