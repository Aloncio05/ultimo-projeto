# Assistente Virtual IA - Guia de Estudos

Protótipo de assistente virtual criado para o Lab **Construa Seu Assistente Virtual Com Inteligência Artificial**.

O assistente ajuda estudantes iniciantes a revisar conceitos de **Python**, **análise de dados**, **visualização**, **segurança cibernética** e **DevSecOps**. Ele responde usando uma base de conhecimento local e evita inventar respostas quando não encontra informação suficiente.

## Objetivo

Ajudar uma pessoa estudante a tirar dúvidas rápidas sobre conteúdos introdutórios de tecnologia, principalmente em momentos de revisão para quizzes, labs e exercícios práticos.

## Para Quem Serve

- Estudantes iniciantes em Python.
- Pessoas revisando conceitos de dados, Pandas, NumPy e Matplotlib.
- Pessoas estudando fundamentos de segurança, OSINT, engenharia social e DevSecOps.

## Como Funciona

O projeto usa uma base de conhecimento em JSON localizada em `data/knowledge_base.json`.

Quando a pessoa faz uma pergunta, a aplicação:

1. Normaliza o texto da pergunta.
2. Compara a pergunta com os tópicos da base de conhecimento.
3. Calcula uma pontuação simples por palavras-chave.
4. Retorna a resposta mais relevante.
5. Informa quando não há informação suficiente.

## Estrutura

```text
assistente-virtual-ia/
  README.md
  data/
    evaluation_questions.json
    knowledge_base.json
  docs/
    AGENT.md
    EVALUATION.md
    PITCH.md
    PROMPTS.md
  src/
    assistant.py
    main.py
```

## Como Executar

Este projeto usa apenas bibliotecas padrão do Python.

```bash
python src/main.py
```

Depois, digite uma pergunta. Exemplos:

```text
O que é um DataFrame?
Para que serve try except?
O que é engenharia social?
Quais são as fases do DevSecOps?
```

Para sair:

```text
sair
```

## Como Avaliar

Para executar os casos de avaliacao simples:

```bash
python src/evaluate.py
```

O script compara o topico esperado com o topico retornado pelo assistente.

## Exemplos de Perguntas

- O que é um DataFrame no Pandas?
- Como acessar o primeiro elemento de um array NumPy?
- Para que serve o bloco finally?
- O que é OSINT?
- O que é DevSecOps?
- Qual a diferença entre hacker e cracker?

## Limitações

- O assistente não consulta internet.
- A base de conhecimento é pequena e pode ser expandida.
- A busca é feita por similaridade simples de palavras, não por modelo generativo externo.
- Quando não sabe responder, ele informa que não tem informação suficiente.

## Os 6 Passos do Desafio

1. **Documentação:** disponível neste README e em `docs/AGENT.md`.
2. **Base de Conhecimento:** disponível em `data/knowledge_base.json`.
3. **Prompts:** disponíveis em `docs/PROMPTS.md`.
4. **Aplicação Funcional:** disponível em `src/main.py` e `src/assistant.py`.
5. **Avaliação e Métricas:** disponível em `docs/EVALUATION.md`, `data/evaluation_questions.json` e `src/evaluate.py`.
6. **Pitch:** disponível em `docs/PITCH.md`.

## Próximas Melhorias

- Adicionar interface web simples.
- Adicionar mais tópicos na base de conhecimento.
- Adicionar integração opcional com uma API de IA usando variável de ambiente.
- Melhorar o ranqueamento das respostas com embeddings.
