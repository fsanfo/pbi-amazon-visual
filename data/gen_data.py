import pandas as pd
from faker import Faker
import random

# Inicializar faker
fake = Faker('pt_BR')

# Parâmetros
num_registros = 100000
percentual_min_desconto = 0.05

# Exemplos de produtos
produtos = ['Notebook', 'Mouse', 'Teclado', 'Monitor', 'Smartphone']

# Garante que pelo menos 20% dos registros recebam desconto
percentual_desconto = random.uniform(percentual_min_desconto, 0.15)
qtd_registros_desconto = int(num_registros * percentual_desconto)
indices_com_desconto = set(random.sample(range(num_registros), qtd_registros_desconto))

# Gerar dados
dados = []
for i in range(num_registros):
    qtde = random.randint(1, 10)
    vunit = round(random.uniform(1.99, 99.9), 2)
    if i in indices_com_desconto:
        fator_desconto = random.uniform(0.70, 0.95)
        vunit = round(vunit * fator_desconto, 2)
    total = round(qtde * vunit,2)
    registro = {
        'DtRef': fake.date_between(start_date='-3y', end_date='today'),
        'NomeCliente': fake.name(),
        'Cidade': fake.city(),
        'Produto': random.choice(produtos),
        'Quantidade': qtde,
        'ValorUnitario': vunit,
        'ValorTotal': total
    }
    dados.append(registro)

# Criar DataFrame e exportar para CSV
df = pd.DataFrame(dados)
df.to_csv('dados_vendas.csv', index=False, sep=';')

print("Arquivo 'dados_vendas.csv' gerado com sucesso!")