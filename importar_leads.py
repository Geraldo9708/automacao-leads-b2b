import os
import pandas as pd
from dotenv import load_dotenv
from supabase import create_client

# Carrega as chaves do arquivo .env
load_dotenv()

def importar_do_excel():
    # Inicializa o cliente do Supabase
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    supabase = create_client(url, key)

    print("Lendo o arquivo Excel que acabamos de gerar...")

    df = pd.read_excel("leads_ficticios.xlsx")
    
    # Converte o conteúdo para uma lista que o banco de dados entende
    lista_leads = df.to_dict(orient='records')

    print(f" Enviando {len(lista_leads)} leads para o Supabase...")
    try:
        # Nome exato da sua tabela no Supabase
        tabela = "bd-leads-automacao-b2b-wpp"
        supabase.table(tabela).insert(lista_leads).execute()
        print("Dados importados com sucesso! Verifique seu painel do Supabase.")
    except Exception as e:
        print(f"Erro na importação: {e}")

if __name__ == "__main__":
    importar_do_excel()