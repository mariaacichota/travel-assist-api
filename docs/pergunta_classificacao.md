# Pergunta de classificação
Dada uma mensagem textual de atendimento no domínio de turismo, qual é a intenção do usuário? A tarefa é classificação supervisionada multiclasse de rótulo único. O dataset Bitext Travel contém 31.658 pares originais e 33 intenções segundo o fornecedor, com cerca de mil exemplos por intenção. As classes incluem reservas, alterações e cancelamentos de voos e viagens, consultas de preços, seguros, horários, bagagem, assentos, check-in, cartão de embarque, reembolso e atendimento humano. A frequência exata por classe após limpeza será exportada em docs/evidence_tp3/class_distribution.csv pelo notebook. Não usar category como alvo nem como entrada, pois não estará disponível antes da classificação. O rótulo intent é nominal: não existe ordenação ou distância numérica entre classes. A regressão linear produz valores contínuos e não fornece probabilidades multiclasse adequadas; a regressão logística com TF-IDF é um candidato supervisionado apropriado. A origem sintética e o idioma inglês limitam generalização a solicitações reais em português. Fonte: https://huggingface.co/datasets/bitext/Bitext-travel-llm-chatbot-training-dataset

A ficha do fornecedor informa 33 intenções, mas lista 32 nomes distintos (check_trip_prices repetido); conferir rótulos reais no CSV. Grupos temáticos abaixo, não equivalentes necessariamente às categorias originais:

- Bagagem: check_baggage_allowance
- Embarque e check-in: get_boarding_pass, print_boarding_pass, check_in
- Taxas e atendimento: check_cancellation_fee, human_agent, get_refund
- Voos: book_flight, cancel_flight, change_flight, check_flight_insurance_coverage, check_flight_offers, check_flight_prices, check_flight_reservation, check_flight_status, purchase_flight_insurance, search_flight, search_flight_insurance
- Assentos e horários: change_seat, choose_seat, check_arrival_time, check_departure_time
- Viagens e preços: book_trip, cancel_trip, change_trip, check_trip_details, check_trip_insurance_coverage, check_trip_offers, check_trip_plan, check_trip_prices, purchase_trip_insurance, search_trip, search_trip_insurance
