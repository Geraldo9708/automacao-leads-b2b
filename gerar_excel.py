import pandas as pd
import random

def gerar_leads_ficticios(quantidade=22):
    nomes_base = ["Carlos", "Ana", "Bruno", "Daniela", "Eduardo", "Fernanda", "Gabriel", "Helena"]
    sobrenomes_base = ["Silva", "Santos", "Oliveira", "Souza", "Pereira", "Costa", "Rodrigues"]
    
    dados = []
    
    # As duas primeiras linhas para teste real
    dados.append({"nome": "Geraldo", "telefone": "5561981757973"}) # COLOQUE SEU NUMERO AQUI
    dados.append({"nome": "Gabi", "telefone": "5561996423026"})
    
    # Gerar o restante até completar a quantidade
    for i in range(3, quantidade + 1):
        nome_completo = f"{random.choice(nomes_base)} {random.choice(sobrenomes_base)} {i}"
        # Gera um número fictício qualquer
        telefone_ficticio = f"55119{random.randint(10000000, 99999999)}"
        dados.append({"nome": nome_completo, "telefone": telefone_ficticio})
        
    df = pd.DataFrame(dados)
    df.to_excel("leads_ficticios.xlsx", index=False)
    print("Arquivo 'leads_ficticios.xlsx' gerado com sucesso!")

if __name__ == "__main__":
    gerar_leads_ficticios()