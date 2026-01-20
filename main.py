import os
import time
import requests
from dotenv import load_dotenv
from supabase import create_client

# Carrega as variáveis de ambiente
load_dotenv()

def enviar_mensagem_wpp(nome, telefone):
    """Envia a mensagem via Z-API com tratamento de segurança."""
    instance_id = os.getenv("Z_API_INSTANCE_ID")
    token = os.getenv("Z_API_TOKEN")
    client_token = os.getenv("Z_API_CLIENT_TOKEN") # Carrega o novo token
    
    url = f"https://api.z-api.io/instances/{instance_id}/token/{token}/send-text"
    
    # Configuração dos cabeçalhos
    headers = {
        "client-token": client_token,
        "Content-Type": "application/json"
    }
    
    payload = {
        "phone": telefone,
        "message": f"Olá {nome}! Este é apenas um teste de automação acadêmico."
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=15)
        if response.status_code in [200, 201]:
            print(f"✅ Sucesso para {nome} ({telefone})")
        else:
            print(f"❌ Erro Z-API ({response.status_code}): {response.text}")
    except Exception as e:
        print(f"❌ Falha na conexão: {e}")

def main():
    # Inicializa Supabase
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    supabase = create_client(url, key)

    print("Iniciando processo de automação...")
    
    try:
        # Busca os 22 leads do banco de dados 
        res = supabase.table("bd-leads-automacao-b2b-wpp").select("*").execute()
        leads = res.data

        if not leads:
            print("Nenhum contato encontrado no banco.")
            return

        print(f" {len(leads)} contatos encontrados. Iniciando envios...")

        for lead in leads:
            enviar_mensagem_wpp(lead['nome'], lead['telefone'])
            # Delay de 5 segundos para segurança da conta (Anti-ban)
            time.sleep(5)
            
        print("Processo de automação concluído!")

    except Exception as e:
        print(f"❌ Erro ao acessar o Supabase: {e}")

if __name__ == "__main__":
    main()