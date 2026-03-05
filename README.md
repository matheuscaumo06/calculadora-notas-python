# 🎓 Sistema de Cadastro e Média de Alunos

Este é um projeto simples desenvolvido em **Python** para consolidar fundamentos de programação e boas práticas de desenvolvimento. O script permite cadastrar alunos, validar notas, calcular médias ponderadas e exibir a situação final (Aprovado ou P3).

## 🚀 Funcionalidades

- **Cadastro Dinâmico:** O usuário define quantos alunos deseja cadastrar.
- **Validação de Dados Estrita:**
  - **Nomes:** Aceita apenas letras e espaços (evitando números ou entradas vazias).
  - **Notas:** Garante que os valores estejam obrigatoriamente entre 0 e 10.
  - **Quantidade:** Impede entradas negativas ou nulas.
- **Tratamento de Erros:** Uso de blocos `try/except` para evitar que o programa trave caso o usuário digite letras em campos numéricos.
- **Cálculo Automático:** Aplica média ponderada (P1 + 2*P2 / 3) e define a situação do aluno com base na nota 5.0.

## 🛠️ Tecnologias e Conceitos Aplicados

- **Linguagem:** Python 3
- **Estruturas de Repetição:** `while True` e `for`.
- **Coleções:** Uso de listas e dicionários para organização dos dados.
- **Modularização:** Funções específicas para cálculo e lógica de negócio.
- **Tratamento de Exceções:** Robustez contra falhas de input (`ValueError`).
