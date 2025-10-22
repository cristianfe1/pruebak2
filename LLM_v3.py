import openai
import os
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-3.5-turbo"

def generar_respuesta(pregunta: str, context: str = "") -> str:
    try:
        system_prompt = "Eres un chatbot que brinda información de los datos que conoce de la forma más breve posible, máximo 15 palabras."
        messages = [
            {"role": "system", "content": system_prompt}
        ]
        if context: messages.append({"role": "system", "content": f"Contexto relevante:\n{context}"})
        messages.append({"role": "assistant", "content": "Si, Sancho Panza es el escudero fiel de Don Quijote."})
        messages.append({"role": "user", "content": pregunta})
        response = openai.chat.completions.create(
            model=OPENAI_MODEL,
            messages=messages,
            max_tokens=128,
            temperature=0.8
        )
        respuesta = response.choices[0].message.content.strip()
    except Exception as e:
        respuesta = f"[Error al generar respuesta: {e}]"
    return respuesta

if __name__ == "__main__":
    print("\n¡Chatbot listo! Escribe tu pregunta (o 'salir' para terminar):\n")
    while True:
        pregunta = input("Tú: ")
        if pregunta.strip().lower() in ["salir", "exit"]:
            print("Chatbot finalizado.")
            break
        respuesta = generar_respuesta(pregunta)
        print(f"Bot: {respuesta}\n")
