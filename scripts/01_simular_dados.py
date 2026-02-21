"""
Script para simular dataset de vendas
Período: 01/01/2023 a 31/12/2023
Autor: Maria F Correia
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def simular_dataset_vendas(n_registros=50):
    """
    Simula um dataset de vendas com n registros
    """
    
    # Configurar seed para reprodutibilidade
    np.random.seed(42)
    random.seed(42)
    
    # Listas de produtos e categorias
    produtos = {
        'Eletrônicos': ['Smartphone', 'Notebook', 'Tablet', 'Fone de Ouvido', 'Smartwatch'],
        'Vestuário': ['Camiseta', 'Calça Jeans', 'Tênis', 'Jaqueta', 'Boné'],
        'Alimentos': ['Café', 'Chocolate', 'Arroz', 'Feijão', 'Azeite'],
        'Livros': ['Ficção', 'Não-Ficção', 'Didático', 'Infantil', 'Técnico']
    }
    
    # Gerar IDs únicos
    ids = [f'VEND{i:04d}' for i in range(1, n_registros + 1)]
    
    # Gerar datas aleatórias em 2023
    inicio = datetime(2023, 1, 1)
    fim = datetime(2023, 12, 31)
    datas = []
    for _ in range(n_registros):
        dias_diferenca = (fim - inicio).days
        dias_aleatorios = random.randint(0, dias_diferenca)
        data = inicio + timedelta(days=dias_aleatorios)
        datas.append(data.strftime('%Y-%m-%d'))
    
    # Gerar produtos e categorias
    categorias = []
    produtos_lista = []
    quantidades = []
    precos = []
    
    for _ in range(n_registros):
        categoria = random.choice(list(produtos.keys()))
        categorias.append(categoria)
        produto = random.choice(produtos[categoria])
        produtos_lista.append(produto)
        quantidade = random.randint(1, 10)
        quantidades.append(quantidade)
        
        if categoria == 'Eletrônicos':
            preco = round(random.uniform(100, 2000), 2)
        elif categoria == 'Vestuário':
            preco = round(random.uniform(30, 300), 2)
        elif categoria == 'Alimentos':
            preco = round(random.uniform(5, 50), 2)
        else:  # Livros
            preco = round(random.uniform(20, 150), 2)
        precos.append(preco)
    
    # Criar DataFrame
    df = pd.DataFrame({
        'ID': ids,
        'Data': datas,
        'Produto': produtos_lista,
        'Categoria': categorias,
        'Quantidade': quantidades,
        'Preço': precos
    })
    
    # Introduzir alguns valores faltantes (5% dos dados)
    for col in df.columns:
        mask = np.random.random(len(df)) < 0.05
        df.loc[mask, col] = np.nan
    
    # Introduzir algumas duplicatas
    duplicatas = df.sample(n=3)
    df = pd.concat([df, duplicatas], ignore_index=True)
    
    return df

if __name__ == "__main__":
    # Criar diretório dados se não existir
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    pasta_raiz = os.path.dirname(pasta_atual)  # Sobe um nível
    pasta_dados = os.path.join(pasta_raiz, 'dados')
    
    # Criar pasta dados se não existir
    os.makedirs(pasta_dados, exist_ok=True)
    
    print(f"📁 Diretório de trabalho: {pasta_raiz}")
    print(f"📁 Diretório de dados: {pasta_dados}")
    
    # Simular dataset
    df_vendas = simular_dataset_vendas(50)
    
    # Caminho completo para o arquivo
    caminho_arquivo = os.path.join(pasta_dados, 'data_simulado.csv')
    
    # Salvar dados brutos
    df_vendas.to_csv(caminho_arquivo, index=False)
    
    print(f"\n✅ Dataset simulado salvo em: {caminho_arquivo}")
    print(f"📊 Número de registros: {len(df_vendas)}")
    print("\n📋 Primeiros registros:")
    print(df_vendas.head())
    print("\n📊 Informações do dataset:")
    print(df_vendas.info())