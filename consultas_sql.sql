/*
Arquivo: consultas_sql.sql
Descrição: Consultas SQL para análise de dados de vendas
Autor: [Seu Nome]
Data: [Data atual]
*/

-- =====================================================
-- CONSULTA 1: Listar produtos com total de vendas
-- =====================================================
/*
Objetivo: Listar o nome do produto, categoria e a soma total de vendas
(Quantidade * Preço) para cada produto, ordenado pelo valor total
em ordem decrescente.
*/

SELECT 
    Produto,
    Categoria,
    SUM(Quantidade * Preço) AS Total_Vendas,
    COUNT(*) AS Numero_Vendas,
    AVG(Preço) AS Preco_Medio,
    SUM(Quantidade) AS Quantidade_Total_Vendida
FROM 
    vendas
GROUP BY 
    Produto, Categoria
ORDER BY 
    Total_Vendas DESC;

/*
Explicação da lógica:
1. Agrupamos por Produto e Categoria para obter uma linha por produto
2. Calculamos o total de vendas multiplicando Quantidade * Preço e somando
3. Incluímos métricas adicionais para análise mais completa
4. Ordenamos do maior para o menor total de vendas
*/

-- =====================================================
-- CONSULTA 2: Produtos com menor venda em Junho/2024
-- =====================================================
/*
Objetivo: Identificar os produtos que venderam menos no mês de junho de 2024
Considerando que temos dados apenas de 2023, vamos criar uma query que
funcionaria com dados de 2024
*/

-- Versão 1: Se tivéssemos dados de 2024
SELECT 
    Produto,
    Categoria,
    SUM(Quantidade * Preço) AS Total_Vendas_Junho_2024,
    SUM(Quantidade) AS Quantidade_Vendida,
    COUNT(DISTINCT DATE(Data)) as Dias_com_Venda
FROM 
    vendas
WHERE 
    YEAR(Data) = 2024 
    AND MONTH(Data) = 6  -- Junho é o mês 6
GROUP BY 
    Produto, Categoria
HAVING 
    SUM(Quantidade * Preço) > 0  -- Apenas produtos com vendas
ORDER BY 
    Total_Vendas_Junho_2024 ASC
LIMIT 10;  -- Top 10 produtos com menores vendas

-- Versão 2: Análise para dados de 2023 (já que simulamos 2023)
-- Esta query nos dá insights sobre como seria a análise para 2024
SELECT 
    Produto,
    Categoria,
    SUM(Quantidade * Preço) AS Total_Vendas,
    SUM(Quantidade) AS Quantidade_Vendida,
    -- Calculamos a média mensal para projeção
    AVG(Quantidade * Preço) AS Media_Mensal,
    -- Identificamos em quais meses o produto teve melhor desempenho
    GROUP_CONCAT(DISTINCT 
        CASE 
            WHEN (Quantidade * Preço) > AVG(Quantidade * Preço) OVER() 
            THEN MONTH(Data) 
        END
    ) AS Meses_Acima_da_Media
FROM 
    vendas
GROUP BY 
    Produto, Categoria
ORDER BY 
    Total_Vendas ASC
LIMIT 10;

/*
Explicação da lógica para a Consulta 2:

Para identificar produtos com baixas vendas em junho/2024:

1. FILTRAGEM POR PERÍODO: Usamos WHERE YEAR(Data) = 2024 AND MONTH(Data) = 6
   para focar apenas no mês de interesse

2. AGRUPAMENTO: Agrupamos por produto para calcular o total por produto

3. ORDENAÇÃO: ORDER BY Total_Vendas ASC coloca os menores valores primeiro

4. LIMITAÇÃO: LIMIT 10 mostra apenas os 10 produtos com pior desempenho

DESAFIO: Como nossos dados são de 2023, não temos dados reais de 2024.
Na versão 2, usei os dados de 2023 para:
- Identificar produtos com baixo desempenho geral
- Calcular médias mensais como proxy para projeções
- Analisar padrões de sazonalidade que podem se repetir em 2024

SUGESTÃO PARA DADOS REAIS:
- Manter um histórico de vendas para poder comparar ano a ano
- Criar uma tabela de metas mensais para cada produto
- Implementar alertas automáticos para produtos com queda nas vendas
*/

-- =====================================================
-- CONSULTAS ADICIONAIS PARA ANÁLISE COMPLETA
-- =====================================================

-- 3. Análise de sazonalidade mensal
SELECT 
    MONTH(Data) as Mes,
    COUNT(DISTINCT Produto) as Produtos_Diferentes,
    SUM(Quantidade * Preço) as Vendas_Totais,
    AVG(Quantidade * Preço) as Ticket_Medio
FROM 
    vendas
GROUP BY 
    MONTH(Data)
ORDER BY 
    Mes;

-- 4. Ranking de categorias por vendas
SELECT 
    Categoria,
    SUM(Quantidade * Preço) as Vendas_Totais,
    COUNT(*) as Transacoes,
    SUM(Quantidade) as Unidades_Vendidas,
    AVG(Preço) as Preco_Medio,
    SUM(Quantidade * Preço) / SUM(Quantidade) as Preco_Medio_Ponderado
FROM 
    vendas
GROUP BY 
    Categoria
ORDER BY 
    Vendas_Totais DESC;

-- 5. Análise de performance mensal por categoria
SELECT 
    Categoria,
    MONTH(Data) as Mes,
    SUM(Quantidade * Preço) as Vendas,
    LAG(SUM(Quantidade * Preço), 1) OVER (
        PARTITION BY Categoria 
        ORDER BY MONTH(Data)
    ) as Vendas_Mes_Anterior,
    (SUM(Quantidade * Preço) - LAG(SUM(Quantidade * Preço), 1) OVER (
        PARTITION BY Categoria 
        ORDER BY MONTH(Data)
    )) / LAG(SUM(Quantidade * Preço), 1) OVER (
        PARTITION BY Categoria 
        ORDER BY MONTH(Data)
    ) * 100 as Variacao_Percentual
FROM 
    vendas
GROUP BY 
    Categoria, MONTH(Data)
ORDER BY 
    Categoria, Mes;