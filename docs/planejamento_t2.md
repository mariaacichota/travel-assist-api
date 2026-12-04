# Planejamento T2
A classificação será supervisionada, multiclasse, utilizando instruction como entrada e intent como alvo. O candidato inicial é regressão logística com TF-IDF de unigramas e bigramas, preservando negações, sem utilizar category, tags ou response como entradas. Dividir por grupos de mensagens normalizadas, buscando estratificação, e ajustar o vetorizador exclusivamente no treino. Comparar com baseline majoritário e SVM linear; ajustar hiperparâmetros por validação cruzada agrupada. Avaliar macro-F1, acurácia, precisão, recall por classe e matriz de confusão. Manter teste independente. Considerar limiar de confiança calibrado e encaminhamento humano. Integrar posteriormente ao /predict.

Colega adversário: [preencher nome confirmado].
URL/IP autorizado: [preencher].
Confirmação de acesso, data e canal: [preencher].
Escopo, horários e restrições autorizados: [preencher].
Não iniciar testes contra terceiros sem autorização explícita. Não utilizar dados reais; preservar disponibilidade e registrar evidências sanitizadas.
