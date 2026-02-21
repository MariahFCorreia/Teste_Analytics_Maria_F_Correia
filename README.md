# Teste para Estagiário de Analytics - Maria F Correia

## 📋 Sobre o Projeto
Este repositório contém a solução completa para o teste de estagiário de analytics, incluindo:
- **Simulação de dataset de vendas** com 50+ registros (2023)
- **Limpeza e tratamento de dados** (valores faltantes, duplicatas, tipos)
- **Análise exploratória** com visualizações e insights
- **Consultas SQL** para análise de dados
- **Relatório de insights** com recomendações estratégicas

## 🗂️ Estrutura do Repositório
Teste_Analytics_Maria F Correia/
│
├── README.md # Este arquivo - documentação principal
├── requirements.txt # Dependências do projeto
├── relatorio_insights.md # Relatório final com insights detalhados
├── consultas_sql.sql # Consultas SQL desenvolvidas
│
├── dados/ # Dados gerados e processados
│ ├── data_simulado.csv # Dados brutos simulados
│ └── data_clean.csv # Dados após limpeza e tratamento
│
├── scripts/ # Códigos Python organizados
│ ├── 01_simular_dados.py # Geração de dados simulados
│ ├── 02_limpeza_analise.py # Limpeza e análises básicas
│ └── 03_analise_exploratoria.py # Análise exploratória detalhada
│
└── visualizacoes/ # Gráficos gerados
├── analises_basicas.png # Visualizações da Parte 1
└── analise_exploratoria_completa.png # Visualizações da Parte 2


## 🚀 Como Executar

### Pré-requisitos
- **Python 3.8 ou superior** (testado com Python 3.13)
- **pip** (gerenciador de pacotes Python)
- **Sistema operacional**: Windows (desenvolvido e testado no Windows)

### Instalação

1. **Clone o repositório** (ou extraia os arquivos):
```bash
git clone https://github.com/MariahFCorreia/Teste_Analytics_Maria_F_Correia.git
cd "Teste_Analytics_Maria F Correia"

2. Instale as dependências:
pip install -r requirements.txt

Execução dos Scripts
IMPORTANTE: Execute os scripts na ordem abaixo, sempre da pasta raiz do projeto:
# PowerShell (Windows)
cd "C:\Users\Lenovo\OneDrive\Documentos\Teste_Analytics_Maria F Correia"

# 1. Gerar dados simulados
python scripts/01_simular_dados.py

# 2. Limpeza e análises básicas
python scripts/02_limpeza_analise.py

# 3. Análise exploratória completa
python scripts/03_analise_exploratoria.py
#Os scripts criarão automaticamente as pastas dados/ e visualizacoes/ se não existirem.

📊 Suposições e Decisões de Projeto
Simulação dos Dados
Período: 01/01/2023 a 31/12/2023

Registros: 50+ (com duplicatas intencionais)

Categorias: Eletrônicos, Vestuário, Alimentos, Livros

Produtos: 20 produtos distintos (5 por categoria)

Preços: Variam por categoria:

Eletrônicos: R$ 100 - R$ 2.000

Vestuário: R$ 30 - R$ 300

Alimentos: R$ 5 - R$ 50

Livros: R$ 20 - R$ 150

Quantidades: 1 a 10 unidades por venda

Valores faltantes: ~5% introduzidos intencionalmente

Duplicatas: 3 registros duplicados adicionados

Tratamento de Dados

Problema	Solução Aplicada
Valores nulos numéricos	Preenchidos com a mediana da coluna
Valores nulos categóricos	Preenchidos com 'Desconhecido'
Duplicatas	Removidas mantendo primeira ocorrência
Tipos de dados	Convertidos para formato adequado
Datas inválidas	Convertidas para datetime ou removidas
Valores negativos	Removidos da análise

Adaptações para Windows

Uso de os.path.join() para caminhos compatíveis
Criação automática de diretórios
Função de busca de arquivos em múltiplos locais
Tratamento de erros para caminhos inexistentes

📈 Resultados das Análises
Parte 1: Limpeza e Análise
✅ Dataset simulado com sucesso
✅ Limpeza completa dos dados
✅ Identificação do produto mais vendido
✅ Cálculo de vendas totais por produto

Parte 2: Análise Exploratória
✅ Gráfico de tendência mensal de vendas
✅ Análise de sazonalidade
✅ Distribuição por categoria
✅ Heatmap de correlações
✅ 3 insights principais identificados

Parte 3: SQL
✅ Consultas para total de vendas por produto
✅ Análise de produtos com baixo desempenho
✅ Consultas complementares para insights

🛠️ Dependências (Versões)
pandas>=2.0.0      # Manipulação e análise de dados
numpy>=1.24.0      # Operações numéricas
matplotlib>=3.7.0  # Visualização de dados
seaborn>=0.12.0    # Visualização estatística
openpyxl>=3.1.0    # Suporte a Excel (se necessário)

📝 Observações Importantes
1. Caminhos de arquivo: Os scripts usam caminhos relativos e são resilientes a diferentes estruturas de diretório
2. Seed aleatória: random.seed(42) e np.random.seed(42) garantem reprodutibilidade
3. Encoding: Todos os arquivos usam UTF-8 para suporte a caracteres especiais
4. Logs: Os scripts exibem mensagens detalhadas do processo
5. Erros: Tratamento robusto para arquivos não encontrados

📧 Contato
Nome: Maria F Correia
Email: https://github.com/MariahFCorreia
LinkedIn: linkedin.com/in/mariah-correia-3ba442205
Data de entrega: 25/02/2024

⭐ Nota: Este projeto foi desenvolvido como parte do processo seletivo para Estagiário de Analytics na Quod.