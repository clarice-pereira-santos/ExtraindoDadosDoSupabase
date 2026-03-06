#Importar bibliotecas
import os
from supabase import create_client, Client 
from dotenv  import load_dotenv
import matplotlib.pyplot as plt
from collections import Counter

#conectar ao Banco de Dados
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(url,key)
print("conectado com sucesso oa supabase!/n")

#Extrair Dados do Supabase
banco = supabase.table("clientes").select("*").execute().data
print(f"{banco}\n")

#filtrar os Dados do banco 
response = supabase.table("clientes").select("estado").execute()
dados = response.data
estados = [cliente["estado"] for cliente in dados]
contagem = Counter (estados)
labels = list(contagem.keys())
valores = list(contagem.values())

#criar um Grafico com as vendas por estado 
plt.figure(figsize=(10, 6))
#plt.bar(labels, valores,color='purple')
plt.pie(valores,labels=labels, autopct='%1.1f%%')
plt.title('Quantidade de vendas por Estado ')
plt.xlabel('Estado')
plt.ylabel('Qtd. Vendas')
plt.savefig('grafico.png')
print("grafico gerado com sucesso\n")

