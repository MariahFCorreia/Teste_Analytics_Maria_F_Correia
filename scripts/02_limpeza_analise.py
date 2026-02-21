"""
Script para limpeza e análise do dataset de vendas
Autor: Maria F Correia
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

def encontrar_caminho_arquivo(nome_arquivo):
    """
    Função para encontrar o caminho correto do arquivo
    """
    # Caminhos possíveis
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    pasta_raiz = os.path.dirname(pasta_atual)
    
    caminhos_possiveis = [
        os.path.join(pasta_raiz, 'dados', nome_arquivo),  # ../dados/arquivo
        os.path.join(pasta_atual, 'dados', nome_arquivo),  # scripts/dados/arquivo
        os.path.join(os.getcwd(), 'dados', nome_arquivo),  # diretório atual/dados/arquivo
        os.path.join(os.getcwd(), nome_arquivo),  # diretório atual/arquivo
    ]
    
    for caminho in caminhos_possiveis:
        if os.path.exists(caminho):
            print(f"✅ Arquivo encontrado em: {caminho}")
            return caminho
    
    print(f"❌ Arquivo {nome_arquivo} não encontrado!")
    print("\n🔍 Caminhos verificados:")
    for caminho in caminhos_possiveis:
        print(f"   - {caminho}")
    return None

def limpar_dataset_vendas(df):
    """
    Realiza a limpeza completa do dataset de vendas
    """
    
    print("=" * 60)
    print("INICIANDO PROCESSO DE LIMPEZA DOS DADOS")
    print("=" * 60)
    
    # Fazer uma cópia
    df_clean = df.copy()
    
    # Informações iniciais
    print("\n📊 INFORMAÇÕES INICIAIS:")
    print(f"Shape original: {df_clean.shape}")
    print(f"Valores nulos por coluna:\n{df_clean.isnull().sum()}")
    print(f"Duplicatas: {df_clean.duplicated().sum()}")
    
    # Tratamento de valores faltantes
    print("\n🛠️ TRATAMENTO DE VALORES FALTANTES:")
    
    # Colunas numéricas
    colunas_numericas = ['Quantidade', 'Preço']
    for col in colunas_numericas:
        if df_clean[col].isnull().any():
            mediana = df_clean[col].median(skipna=True)
            df_clean[col].fillna(mediana, inplace=True)
            print(f"  ✓ Preenchidos {col} com mediana: {mediana:.2f}")
    
    # Colunas categóricas
    colunas_categoricas = ['ID', 'Data', 'Produto', 'Categoria']
    for col in colunas_categoricas:
        if df_clean[col].isnull().any():
            df_clean[col].fillna('Desconhecido', inplace=True)
            print(f"  ✓ Preenchidos {col} com 'Desconhecido'")
    
    # Remoção de duplicatas
    print("\n🔄 REMOÇÃO DE DUPLICATAS:")
    duplicatas_antes = df_clean.duplicated().sum()
    if duplicatas_antes > 0:
        df_clean = df_clean.drop_duplicates(keep='first')
        print(f"  ✓ Duplicatas removidas: {duplicatas_antes}")
    else:
        print("  ✓ Nenhuma duplicata encontrada")
    
    # Conversão de tipos
    print("\n🔄 CONVERSÃO DE TIPOS:")
    df_clean['Data'] = pd.to_datetime(df_clean['Data'], errors='coerce')
    print("  ✓ Data convertida para datetime")
    
    df_clean['Quantidade'] = pd.to_numeric(df_clean['Quantidade'], errors='coerce')
    df_clean['Preço'] = pd.to_numeric(df_clean['Preço'], errors='coerce')
    print("  ✓ Quantidade e Preço convertidos para numérico")
    
    # Remover valores inválidos
    print("\n✅ VALIDAÇÃO DE DADOS:")
    tamanho_antes = len(df_clean)
    df_clean = df_clean[df_clean['Quantidade'] > 0].copy()
    df_clean = df_clean[df_clean['Preço'] > 0].copy()
    df_clean = df_clean[df_clean['Data'].notna()].copy()
    
    tamanho_depois = len(df_clean)
    print(f"  ✓ Registros removidos: {tamanho_antes - tamanho_depois}")
    print(f"  ✓ Registros válidos: {tamanho_depois}")
    
    # Reset index
    df_clean = df_clean.reset_index(drop=True)
    
    # Criar coluna de valor total
    df_clean['Valor_Total'] = df_clean['Quantidade'] * df_clean['Preço']
    print("\n✨ COLUNA CRIADA:")
    print("  ✓ 'Valor_Total' = Quantidade * Preço")
    
    print("\n" + "=" * 60)
    print("✅ LIMPEZA CONCLUÍDA!")
    print("=" * 60)
    
    return df_clean

def analisar_vendas(df_clean):
    """
    Realiza análises sobre o dataset limpo
    """
    
    print("\n" + "=" * 60)
    print("ANÁLISE DE VENDAS")
    print("=" * 60)
    
    # Estatísticas descritivas
    print("\n📊 ESTATÍSTICAS DESCRITIVAS:")
    desc_stats = df_clean[['Quantidade', 'Preço', 'Valor_Total']].describe()
    print(desc_stats.round(2))
    
    # Total de vendas por produto
    print("\n🏆 TOTAL DE VENDAS POR PRODUTO (TOP 10):")
    vendas_por_produto = df_clean.groupby('Produto', observed=True)['Valor_Total'].sum().sort_values(ascending=False)
    
    for i, (produto, valor) in enumerate(vendas_por_produto.head(10).items(), 1):
        print(f"  {i:2d}. {produto:20s} R$ {valor:>12,.2f}")
    
    # Produto com maior vendas
    if not vendas_por_produto.empty:
        produto_top = vendas_por_produto.idxmax()
        valor_top = vendas_por_produto.max()
        print(f"\n🥇 PRODUTO COM MAIOR VENDAS TOTAIS:")
        print(f"   Produto: {produto_top}")
        print(f"   Valor Total: R$ {valor_top:,.2f}")
    
    # Análises adicionais
    print("\n📈 ANÁLISES ADICIONAIS:")
    
    # Vendas por categoria
    vendas_por_categoria = df_clean.groupby('Categoria', observed=True)['Valor_Total'].sum().sort_values(ascending=False)
    print("\n   Vendas por Categoria:")
    for categoria, valor in vendas_por_categoria.items():
        percentual = (valor / vendas_por_categoria.sum()) * 100
        print(f"   - {categoria:15s} R$ {valor:>12,.2f} ({percentual:.1f}%)")
    
    return vendas_por_produto

def criar_visualizacoes_basicas(df_clean, vendas_por_produto, pasta_visualizacoes):
    """
    Cria visualizações básicas para análise
    """
    
    # Configurar estilo
    try:
        plt.style.use('seaborn-v0_8-darkgrid')
    except:
        plt.style.use('default')
    
    # Criar figura
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('Análise de Vendas - Dataset Simulado', fontsize=16, fontweight='bold')
    
    # 1. Top 10 produtos
    ax1 = axes[0, 0]
    top_10 = vendas_por_produto.head(10)
    cores = plt.cm.viridis(np.linspace(0.2, 0.9, len(top_10)))
    bars = ax1.bar(range(len(top_10)), top_10.values, color=cores)
    ax1.set_title('Top 10 Produtos por Valor Total de Vendas', fontsize=12)
    ax1.set_xlabel('Produtos')
    ax1.set_ylabel('Valor Total (R$)')
    ax1.set_xticks(range(len(top_10)))
    ax1.set_xticklabels(top_10.index, rotation=45, ha='right')
    
    for bar, valor in zip(bars, top_10.values):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                f'R${valor:,.0f}', ha='center', va='bottom', fontsize=8)
    
    # 2. Boxplot por categoria
    ax2 = axes[0, 1]
    categorias = df_clean['Categoria'].unique()
    dados_boxplot = [df_clean[df_clean['Categoria'] == cat]['Preço'].dropna() for cat in categorias]
    bp = ax2.boxplot(dados_boxplot, labels=categorias, patch_artist=True)
    
    for patch, color in zip(bp['boxes'], plt.cm.Set3(np.linspace(0, 1, len(categorias)))):
        patch.set_facecolor(color)
    
    ax2.set_title('Distribuição de Preços por Categoria', fontsize=12)
    ax2.set_xlabel('Categoria')
    ax2.set_ylabel('Preço (R$)')
    ax2.tick_params(axis='x', rotation=45)
    
    # 3. Histograma de quantidades
    ax3 = axes[1, 0]
    ax3.hist(df_clean['Quantidade'].dropna(), bins=10, edgecolor='black', alpha=0.7, color='#2E86AB')
    ax3.set_title('Distribuição das Quantidades Vendidas', fontsize=12)
    ax3.set_xlabel('Quantidade')
    ax3.set_ylabel('Frequência')
    
    # 4. Pizza por categoria
    ax4 = axes[1, 1]
    vendas_categoria = df_clean.groupby('Categoria', observed=True)['Valor_Total'].sum()
    cores_pizza = plt.cm.Set3(np.linspace(0, 1, len(vendas_categoria)))
    wedges, texts, autotexts = ax4.pie(
        vendas_categoria.values,
        labels=vendas_categoria.index,
        autopct='%1.1f%%',
        colors=cores_pizza,
        startangle=90
    )
    for autotext in autotexts:
        autotext.set_color('black')
        autotext.set_fontsize(9)
    ax4.set_title('Distribuição de Vendas por Categoria', fontsize=12)
    
    plt.tight_layout()
    
    # Salvar
    caminho_grafico = os.path.join(pasta_visualizacoes, 'analises_basicas.png')
    plt.savefig(caminho_grafico, dpi=300, bbox_inches='tight')
    print(f"\n✅ Visualizações salvas em: {caminho_grafico}")
    plt.show()

if __name__ == "__main__":
    # Encontrar caminhos
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    pasta_raiz = os.path.dirname(pasta_atual)
    pasta_dados = os.path.join(pasta_raiz, 'dados')
    pasta_visualizacoes = os.path.join(pasta_raiz, 'visualizacoes')
    
    # Criar pastas necessárias
    os.makedirs(pasta_dados, exist_ok=True)
    os.makedirs(pasta_visualizacoes, exist_ok=True)
    
    print(f"📁 Pasta raiz: {pasta_raiz}")
    print(f"📁 Pasta dados: {pasta_dados}")
    print(f"📁 Pasta visualizações: {pasta_visualizacoes}")
    
    # Encontrar arquivo de dados
    caminho_arquivo = encontrar_caminho_arquivo('data_simulado.csv')
    
    if caminho_arquivo is None:
        print("\n❌ Arquivo não encontrado! Execute primeiro o script 01_simular_dados.py")
        exit(1)
    
    # Carregar dados
    df = pd.read_csv(caminho_arquivo)
    print(f"\n📊 Dados carregados: {len(df)} registros")
    
    # Limpar dados
    df_clean = limpar_dataset_vendas(df)
    
    # Salvar dados limpos
    caminho_clean = os.path.join(pasta_dados, 'data_clean.csv')
    df_clean.to_csv(caminho_clean, index=False)
    print(f"\n✅ Dados limpos salvos em: {caminho_clean}")
    
    # Realizar análises
    vendas_por_produto = analisar_vendas(df_clean)
    
    # Criar visualizações
    criar_visualizacoes_basicas(df_clean, vendas_por_produto, pasta_visualizacoes)
    
    print("\n" + "=" * 60)
    print("🎉 PROCESSO COMPLETO FINALIZADO!")
    print("=" * 60)