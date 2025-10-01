from openai import OpenAI
import json



def cliente_jason(file,num):
# Abrir JSON
    with open(file, "r") as file:
        data = json.load(file)

    # Seleccionar un cliente (por ejemplo el primero)
    cliente = data[num]

    # Escoger solo algunos campos
    campos_deseados = ["name", "product", "monthly_charges","tenure","churn_risk","reason_for_leaving"]

    cliente = {campo: cliente[campo] for campo in campos_deseados}
    return cliente
# print(cliente_jason("churn.json",2))


# Inicializar cliente
client = OpenAI()  # o configúralo con la variable de entorno OPENAI_API_KEY

SYSTEM_PROMPT = """
Eres un especialista en retención de clientes de un banco en Perú. 
Tu tarea es generar correos personalizados para convencer al cliente de quedarse con su producto. 
Reglas:
- Devuelve SOLO en formato JSON con campos: "asunto" y "cuerpo".
- Incluye saludo con el nombre del cliente.
- Menciona el producto exacto.
- Ofrece un beneficio o propuesta clara relacionada con el motivo de cancelación.
- Cierra con un CTA (ej. link, llamada).
- Máximo 250 palabras en el cuerpo.
- No inventes datos que no se encuentran en el input
- Agregar al final responder el correo o llamar al o llamando al +51 1 234-5678.
"""

USER_PROMPT=f"""
Datos del cliente:
{cliente_jason("churn.json",2)}
Genera el correo en formato JSON con subject y body.
"""

# Hacer una petición de chat
response = client.chat.completions.create(
    model="gpt-5-nano",   # puedes usar gpt-4o, gpt-4.1, gpt-5, etc.
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": USER_PROMPT}
    ],
    temperature=1.0
)

# Imprimir respuesta
print(response.choices[0].message.content)






