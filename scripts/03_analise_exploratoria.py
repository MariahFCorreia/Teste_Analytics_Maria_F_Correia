"""
Script para análise exploratória detalhada dos dados de vendas
Autor: Maria F Correia
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def encontrar_caminho_arquivo(nome_arquivo):
    """
    Função para encontrar o caminho correto do arquivo
    """
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    pasta_raiz = os.path.dirname(pasta_atual)
    
    caminhos_possiveis = [
        os.path.join(pasta_raiz, 'dados', nome_arquivo),
        os.path.join(pasta_atual, 'dados', nome_arquivo),
        os.path.join(os.getcwd(), 'dados', nome_arquivo),
        os.path.join(os.getcwd(), nome_arquivo),
    ]
    
    for caminho in caminhos_possiveis:
        if os.path.exists(caminho):
            print(f"✅ Arquivo encontrado: {caminho}")
            return caminho
    
    return None

def analise_exploratoria_completa(df, pasta_visualizacoes):
    """
    Realiza análise exploratória completa dos dados de vendas
    """
    
    print("=" * 60)
    print("ANÁLISE EXPLORATÓRIA DE DADOS DE VENDAS")
    print("=" * 60)
    
    # Configurar estilo
    try:
        plt.style.use('seaborn-v0_8-darkgrid')
    except:
        plt.style.use('default')
    
    # Preparar dados temporais
    df['Ano_Mes'] = df['Data'].dt.to_period('M')
    df['Mes'] = df['Data'].dt.month
    df['Dia_Semana'] = df['Data'].dt.day_name()
    df['Nome_Mes'] = df['Data'].dt.strftime('%B')
    
    # Dicionário de meses em português
    meses_pt = {
        1: 'Janeiro', 2: 'Fevereiro', 3: 'Março', 4: 'Abril',
        5: 'Maio', 6: 'Junho', 7: 'Julho', 8: 'Agosto',
        9: 'Setembro', 10: 'Outubro', 11: 'Novembro', 12: 'Dezembro'
    }
    df['Mes_PT'] = df['Mes'].map(meses_pt)
    
    # 1. GRÁFICO DE TENDÊNCIA MENSAL
    print("\n📈 1. CRIANDO GRÁFICO DE TENDÊNCIA MENSAL...")
    
    # Agregar vendas por mês
    vendas_mensais = df.groupby(['Mes', 'Mes_PT'])['Valor_Total'].agg(['sum', 'mean', 'count']).reset_index()
    vendas_mensais = vendas_mensais.sort_values('Mes')
    
    # Criar figura com subplots
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Análise Exploratória de Vendas - 2023', fontsize=16, fontweight='bold')
    
    # Gráfico 1: Tendência mensal
    ax1 = axes[0, 0]
    ax1.plot(vendas_mensais['Mes'], vendas_mensais['sum'], 
             marker='o', linewidth=2, markersize=8, color='#2E86AB', label='Vendas Totais')
    ax1.set_title('Tendência de Vendas ao Longo do Tempo', fontsize=14)
    ax1.set_xlabel('Mês')
    ax1.set_ylabel('Valor Total de Vendas (R$)')
    ax1.set_xticks(range(1, 13))
    ax1.set_xticklabels([meses_pt[i][:3] for i in range(1, 13)])
    ax1.grid(True, alpha=0.3)
    ax1.legend()
    
    # Adicionar valores
    for _, row in vendas_mensais.iterrows():
        ax1.text(row['Mes'], row['sum'] + 50, f'R${row["sum"]:,.0f}', 
                ha='center', va='bottom', fontsize=9)
    
    # Gráfico 2: Vendas por dia da semana
    ax2 = axes[0, 1]
    dias_ordem = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    dias_pt = {'Monday': 'Segunda', 'Tuesday': 'Terça', 'Wednesday': 'Quarta',
               'Thursday': 'Quinta', 'Friday': 'Sexta', 'Saturday': 'Sábado', 'Sunday': 'Domingo'}
    
    vendas_dia_semana = df.groupby('Dia_Semana')['Valor_Total'].agg(['sum', 'mean']).reindex(dias_ordem)
    vendas_dia_semana.index = [dias_pt[d] for d in dias_ordem]
    
    cores = plt.cm.viridis(np.linspace(0.2, 0.8, 7))
    bars = ax2.bar(vendas_dia_semana.index, vendas_dia_semana['sum'], color=cores)
    ax2.set_title('Vendas por Dia da Semana', fontsize=14)
    ax2.set_xlabel('Dia da Semana')
    ax2.set_ylabel('Valor Total (R$)')
    ax2.tick_params(axis='x', rotation=45)
    
    for bar, valor in zip(bars, vendas_dia_semana['sum']):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                f'R${valor:,.0f}', ha='center', va='bottom', fontsize=8)
    
    # Gráfico 3: Top 10 produtos
    ax3 = axes[1, 0]
    top_produtos = df.groupby('Produto')['Valor_Total'].sum().sort_values(ascending=False).head(10)
    cores = plt.cm.plasma(np.linspace(0.2, 0.8, 10))
    bars = ax3.barh(range(len(top_produtos)), top_produtos.values[::-1], color=cores[::-1])
    ax3.set_title('Top 10 Produtos por Vendas Totais', fontsize=14)
    ax3.set_xlabel('Valor Total (R$)')
    ax3.set_ylabel('Produto')
    ax3.set_yticks(range(len(top_produtos)))
    ax3.set_yticklabels(top_produtos.index[::-1])
    
    # Gráfico 4: Heatmap de correlação
    ax4 = axes[1, 1]
    
    # Preparar dados para correlação
    df_corr = df[['Quantidade', 'Preço', 'Valor_Total']].copy()
    
    # Adicionar variáveis dummy para categorias (top 3)
    top_categorias = df['Categoria'].value_counts().head(3).index
    for cat in top_categorias:
        df_corr[f'Cat_{cat}'] = (df['Categoria'] == cat).astype(int)
    
    # Calcular correlação
    correlacao = df_corr.corr()
    
    # Criar heatmap
    mask = np.triu(np.ones_like(correlacao, dtype=bool), k=1)
    sns.heatmap(correlacao, mask=mask, annot=True, cmap='coolwarm', 
                center=0, square=True, ax=ax4, fmt='.2f',
                cbar_kws={"shrink": 0.8})
    ax4.set_title('Matriz de Correlação', fontsize=14)
    
    plt.tight_layout()
    
    # Salvar
    caminho_grafico = os.path.join(pasta_visualizacoes, 'analise_exploratoria_completa.png')
    plt.savefig(caminho_grafico, dpi=300, bbox_inches='tight')
    print(f"✅ Gráfico salvo em: {caminho_grafico}")
    plt.show()
    
    # 2. IDENTIFICAR INSIGHTS
    print("\n🔍 2. IDENTIFICANDO INSIGHTS...")
    
    insights = []
    
    # Insight 1: Sazonalidade
    mes_max = vendas_mensais.loc[vendas_mensais['sum'].idxmax()]
    mes_min = vendas_mensais.loc[vendas_mensais['sum'].idxmin()]
    
    print(f"\n📊 INSIGHT 1 - SAZONALIDADE:")
    print(f"✓ Mês com maior venda: {mes_max['Mes_PT']} (R$ {mes_max['sum']:,.2f})")
    print(f"✓ Mês com menor venda: {mes_min['Mes_PT']} (R$ {mes_min['sum']:,.2f})")
    
    if mes_max['sum'] > 0 and mes_min['sum'] > 0:
        variacao = ((mes_max['sum'] - mes_min['sum']) / mes_min['sum']) * 100
        print(f"✓ Variação: {variacao:.1f}%")
        
        insights.append({
            'tipo': 'Sazonalidade',
            'descricao': f'As vendas apresentam forte sazonalidade, com pico em {mes_max["Mes_PT"]} e vale em {mes_min["Mes_PT"]}.',
            'variacao': f'{variacao:.1f}%',
            'recomendacao': 'Planejar estoque e campanhas para períodos de alta demanda.'
        })
    
    # Insight 2: Categorias
    vendas_categoria = df.groupby('Categoria').agg({
        'Valor_Total': 'sum',
        'Quantidade': 'sum',
        'ID': 'count'
    }).round(2)
    
    vendas_categoria['Ticket_Medio'] = vendas_categoria['Valor_Total'] / vendas_categoria['ID']
    vendas_categoria = vendas_categoria.sort_values('Valor_Total', ascending=False)
    
    print(f"\n📊 INSIGHT 2 - CATEGORIAS:")
    cat_top = vendas_categoria.index[0]
    print(f"✓ Categoria destaque: {cat_top}")
    print(f"  - Vendas: R$ {vendas_categoria.loc[cat_top, 'Valor_Total']:,.2f}")
    print(f"  - Ticket médio: R$ {vendas_categoria.loc[cat_top, 'Ticket_Medio']:.2f}")
    
    insights.append({
        'tipo': 'Categorias',
        'descricao': f'A categoria {cat_top} é a mais rentável.',
        'ticket_medio': f'R$ {vendas_categoria.loc[cat_top, "Ticket_Medio"]:.2f}',
        'recomendacao': 'Focar marketing na categoria de maior desempenho.'
    })
    
    # Insight 3: Ticket médio
    ticket_medio_geral = df['Valor_Total'].mean()
    print(f"\n📊 INSIGHT 3 - TICKET MÉDIO:")
    print(f"✓ Ticket médio geral: R$ {ticket_medio_geral:.2f}")
    
    insights.append({
        'tipo': 'Ticket Médio',
        'descricao': f'O ticket médio geral é de R$ {ticket_medio_geral:.2f}.',
        'recomendacao': 'Criar combos para aumentar o ticket médio.'
    })
    
    return insights

def criar_relatorio_insights(insights, pasta_raiz):
    """
    Cria um resumo dos insights encontrados
    """
    
    print("\n" + "=" * 60)
    print("📝 RESUMO DOS INSIGHTS ENCONTRADOS")
    print("=" * 60)
    
    for i, insight in enumerate(insights, 1):
        print(f"\nINSIGHT {i}: {insight['tipo']}")
        print(f"✓ {insight['descricao']}")
        print(f"💡 Recomendação: {insight['recomendacao']}")
    
    # Salvar em arquivo
    caminho_relatorio = os.path.join(pasta_raiz, 'relatorio_insights.md')
    
    with open(caminho_relatorio, 'w', encoding='utf-8') as f:
        f.write("# Relatório de Insights - Análise de Vendas 2023\n\n")
        f.write(f"**Data:** {datetime.now().strftime('%d/%m/%Y %H:%M')}\n")
        f.write(f"**Autor:** Maria F Correia\n\n")
        
        f.write("## Resumo Executivo\n\n")
        f.write("Esta análise explorou dados de vendas simulados para o ano de 2023, ")
        f.write("identificando padrões significativos que podem orientar decisões estratégicas.\n\n")
        
        f.write("## Principais Insights\n\n")
        
        for i, insight in enumerate(insights, 1):
            f.write(f"### {i}. {insight['tipo']}\n")
            f.write(f"**Observação:** {insight['descricao']}\n\n")
            f.write(f"**Recomendação:** {insight['recomendacao']}\n\n")
        
        f.write("## Conclusão\n\n")
        f.write("Os insights identificados fornecem uma base sólida para ")
        f.write("otimização de estoque, estratégias de marketing e aumento de receita.\n\n")
        
        f.write("---\n")
        f.write("*Análise realizada como parte do teste para estagiário de analytics*\n")
    
    print(f"\n✅ Relatório salvo em: {caminho_relatorio}")

if __name__ == "__main__":
    # Configurar caminhos
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    pasta_raiz = os.path.dirname(pasta_atual)
    pasta_dados = os.path.join(pasta_raiz, 'dados')
    pasta_visualizacoes = os.path.join(pasta_raiz, 'visualizacoes')
    
    # Criar pastas
    os.makedirs(pasta_dados, exist_ok=True)
    os.makedirs(pasta_visualizacoes, exist_ok=True)
    
    print(f"📁 Pasta raiz: {pasta_raiz}")
    
    # Encontrar arquivo de dados limpos
    caminho_arquivo = encontrar_caminho_arquivo('data_clean.csv')
    
    if caminho_arquivo is None:
        print("\n❌ Arquivo data_clean.csv não encontrado!")
        print("Execute primeiro o script 02_limpeza_analise.py")
        exit(1)
    
    # Carregar dados
    df = pd.read_csv(caminho_arquivo)
    df['Data'] = pd.to_datetime(df['Data'])
    
    print(f"\n📊 Dados carregados: {len(df)} registros")
    print(f"📊 Período: {df['Data'].min().date()} a {df['Data'].max().date()}")
    
    # Realizar análise
    insights = analise_exploratoria_completa(df, pasta_visualizacoes)
    
    # Criar relatório
    criar_relatorio_insights(insights, pasta_raiz)
    
    print("\n" + "=" * 60)
    print("🎉 ANÁLISE EXPLORATÓRIA CONCLUÍDA!")
    print("=" * 60)