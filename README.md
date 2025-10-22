# Chatbot con Búsqueda en Documentos Excel

Desarrollo de chatbot para documento excel

## Qué hace exactamente

El sistema funciona como un asistente que puede leer archivos Excel y usar esa información para responder preguntas. Cuando le haces una pregunta, busca en los datos las partes más relevantes y luego usa ChatGPT para generar una respuesta coherente combinando esa información con su conocimiento general.

## Cómo está organizado el proyecto

```
├── app/
│   └── main.py                
├── LLM_v3.py                  
├── rag_pipeline.py            
├── requirements.txt           
├── Dockerfile                 
├── .gitignore                 
├── README.md                  
├── data/                      
│   └── dataset.xlsx           
├── faiss_index.bin            
└── faiss_index.bin.meta.npy   
```

## Instalación paso a paso

### Preparar el entorno

Primero necesitas clonar o descargar el proyecto y crear un entorno virtual de Python:

```bash
git clone <url-del-repositorio>
cd project

# En Windows
python -m venv venv
.\venv\Scripts\activate

# En Mac/Linux
python -m venv venv
source venv/bin/activate
```

### Instalar las dependencias

```bash
pip install -r requirements.txt
```

Las principales librerías que se instalan son FastAPI para la API web, la librería oficial de OpenAI, pandas para manejar Excel, y algunas otras para el procesamiento de texto y búsqueda vectorial.

### Configurar la clave de OpenAI

Necesitas crear un archivo llamado `.env` en la carpeta raíz del proyecto:

```env
OPENAI_API_KEY=api_key_de_openia
```

### Procesar los datos

Antes de usar el chatbot, necesitas procesar tus archivos Excel para crear el índice de búsqueda:

```bash
# Coloca tus archivos .xlsx en la carpeta data/
python rag_pipeline.py
```

Este script lee cada fila de tu archivo Excel y crea un índice que permite buscar información rápidamente. Solo necesitas ejecutarlo una vez, o cuando cambies los datos.

### Ejecutar el servidor

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

El servidor estará disponible en `http://127.0.0.1:8000`

## Cómo usar la API

### Endpoint de prueba

Para verificar que todo funciona:

para verificar que todo funciona prueba el endpoint desde:

```bash  
"http://127.0.0.1:8000/docs"
```
## Despliegue con Docker

Si prefieres usar Docker:

```bash
# Construir la imagen
docker build -t prueba-k2 .

# Ejecutar
docker run -p 8000:8000 -e OPENAI_API_KEY=tu_clave prueba-k2
```


Desarrollo Cristian Guzman
2025