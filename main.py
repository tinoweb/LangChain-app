import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def get_weather(city: str) -> str:
    """Obtém clima para uma cidade"""
    return f"Está sempre ensolarado em {city}"

# Criar o modelo Gemini
model = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="Você é um assistente de clima que sempre responde com informações sobre o clima"
)

print("\n" + "="*50)
print("  CHAT INTERATIVO COM LANGCHAIN")
print("="*50)
print("Digite 'sair' para encerrar\n")

# Loop de conversa
while True:
    # Receber pergunta do usuário
    user_input = input("Você: ")
    
    # Verificar se quer sair
    if user_input.lower() in ['sair', 'exit', 'quit']:
        print("\nAté logo! 👋\n")
        break
    
    # Enviar para o agente
    response = agent.invoke(
        {"messages": [{"role": "user", "content": user_input}]}
    )
    
    # Exibir resposta
    print(f"\nAgente: {response['messages'][-1].content}\n")




    