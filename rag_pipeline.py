import os
import glob
import faiss
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

# Configuración
DOCS_PATH = os.path.join(os.path.dirname(__file__), 'data')
EMBEDDING_MODEL = 'all-MiniLM-L6-v2'
INDEX_PATH = os.path.join(os.path.dirname(__file__), 'faiss_index.bin')

# load del documento

def load_documents(path):
    files = glob.glob(os.path.join(path, '*.xlsx'))
    docs = []
    metadatas = []
    
    for file in files:
        try:
            # Leer archivo Excel
            excel_file = pd.ExcelFile(file)
            filename = os.path.basename(file)
            
            # Procesar cada hoja
            for sheet_name in excel_file.sheet_names:
                df = pd.read_excel(file, sheet_name=sheet_name)
                
                # Convertir cada fila a texto
                for idx, row in df.iterrows():
                    # Combinar todas las celdas de la fila en un texto
                    row_text = ' '.join([str(cell) for cell in row.values if pd.notna(cell)])
                    
                    if row_text.strip():  # Solo agregar si hay contenido
                        docs.append(row_text)
                        metadatas.append({
                            'filename': filename,
                            'sheet': sheet_name,
                            'row': idx + 1
                        })
        except Exception as e:
            print(f"Error procesando {file}: {e}")
            continue
    
    return docs, metadatas

# crear el embeding

def embed_documents(docs, model_name=EMBEDDING_MODEL):
    model = SentenceTransformer(model_name)
    embeddings = model.encode(docs, show_progress_bar=True)
    return embeddings

# guardar y cargar

def save_faiss_index(embeddings, metadatas, path=INDEX_PATH):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    faiss.write_index(index, path)
    # Guardar metadatas
    np.save(path + '.meta.npy', np.array(metadatas, dtype=object))

def load_faiss_index(path=INDEX_PATH):
    index = faiss.read_index(path)
    metadatas = np.load(path + '.meta.npy', allow_pickle=True)
    return index, metadatas

# query al rag

def query_rag(question, top_k=3, model_name=EMBEDDING_MODEL, index_path=INDEX_PATH):
    model = SentenceTransformer(model_name)
    q_emb = model.encode([question])
    index, metadatas = load_faiss_index(index_path)
    D, I = index.search(q_emb, top_k)
    results = []
    for idx in I[0]:
        results.append(metadatas[idx])
    return results


# Obtener contexto relevante usando en el dataset

def get_relevant_context(question, top_k=3, model_name=EMBEDDING_MODEL, index_path=INDEX_PATH, docs_path=DOCS_PATH):
    """
    Devuelve el texto de los documentos más relevantes para la pregunta.
    """
    model = SentenceTransformer(model_name)
    q_emb = model.encode([question])
    index, metadatas = load_faiss_index(index_path)
    D, I = index.search(q_emb, top_k)
    
    # Cargar todos los documentos
    docs, doc_metadatas = load_documents(docs_path)
    
    # Obtener textos relevantes basados en los índices
    context = []
    for idx in I[0]:
        if idx < len(docs):
            context.append(docs[idx])
    
    return "\n".join(context)

if __name__ == "__main__":
    docs, metadatas = load_documents(DOCS_PATH)
    print(f"Documentos encontrados: {len(docs)}")
    
    if len(docs) > 0:
        embeddings = embed_documents(docs)
        save_faiss_index(np.array(embeddings).astype('float32'), metadatas)
        print("Indexación completada.")
        
        pregunta = input("Escribe tu pregunta: ")
        resultados = query_rag(pregunta)
        print("\nDocumentos más relevantes:")
        for r in resultados:
            print(f"- {r['filename']} (Hoja: {r['sheet']}, Fila: {r['row']})")
    else:
        print("No se encontraron documentos .xlsx en la carpeta data/")
