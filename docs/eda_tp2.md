# Relatório EDA — TP2
## Problema
Identificar padrões de mensagens e intenções de atendimento turístico para preparar a classificação supervisionada.
## Dados
Dataset Bitext Travel, conforme docs/dataset.md. Mensagens em inglês, sintéticas. O notebook reproduz a limpeza do TP1 e preserva a fonte original.
## Análise
Foram programadas análises de Pearson, dispersão de palavras e caracteres e de intenções por categoria, teste bilateral Mann–Whitney U (alfa 0,05) e medidas de equilíbrio. Registrar os resultados reais após executar notebooks/tp2_eda.ipynb.
## Insights principais
H1: preencher correlação entre volume e número de intenções. H2: preencher grupos, tamanhos, medianas, U, p e efeito rank-biserial; p menor que 0,05 indica rejeição de H0, não causalidade. H3: preencher razão máximo/mínimo e coeficiente de variação. A relação caracteres/palavras é estrutural.
## Limitações
Origem sintética, idioma inglês, dependência entre frases geradas por templates e possíveis rótulos ambíguos. Não generalizar frequências à população real.
## Próximos passos
Separar treino e teste por grupos de mensagens semelhantes, revisar conflitos de rótulos, treinar classificador e avaliar macro-F1 e matriz de confusão.
