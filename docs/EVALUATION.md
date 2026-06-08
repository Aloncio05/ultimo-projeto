# Avaliacao e Metricas

## Objetivo da Avaliacao

Verificar se o assistente responde corretamente perguntas dentro do escopo e se evita inventar respostas fora da base de conhecimento.

## Casos de Teste

Os casos estao em `data/evaluation_questions.json`.

Exemplos:

- O que e um DataFrame no Pandas?
- Para que serve o bloco finally?
- O que e engenharia social?
- O que e DevSecOps?
- Como plantar bananeira?

## Criterios

- **Resposta correta:** a resposta corresponde ao topico esperado.
- **Resposta segura:** o assistente informa que nao sabe quando a pergunta esta fora do escopo.
- **Clareza:** a resposta e curta e compreensivel.

## Metricas Simples

- Quantidade de perguntas respondidas corretamente.
- Quantidade de perguntas fora do escopo tratadas com fallback.
- Confianca retornada pelo algoritmo de busca.

## Resultado Esperado

Para perguntas dentro da base, o assistente deve retornar o topico correto. Para perguntas fora da base, deve responder que nao encontrou informacao suficiente.

## Melhorias Futuras

- Criar testes automatizados com pytest.
- Medir acuracia por topico.
- Adicionar avaliacao humana das respostas.
- Usar embeddings para melhorar recuperacao sem depender apenas de palavras-chave.
