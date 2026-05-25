**Visão Geral**

Este repositório contém um protótipo de sistema multiagente voltado para pesquisa em gestão de segurança em sistemas autônomos. O objetivo é servir como um teste prático baseado na leitura do artigo "A Novel Zero-Trust Identity Framework for Agentic AI_ Decentralized Authentication and Fine-Grained Access Control - MindMeister Mapa mental".

**Propósito do Teste**

Este trabalho é um teste acadêmico realizado para candidatura à bolsa de pesquisa em gestão de segurança em sistemas multi agentes autônomos. O protótipo explora conceitos de identidade descentralizada, autenticação sem confiança (zero-trust) e controlo de acesso granular aplicados a agentes autônomos.

**Base Teórica**

O teste foi desenvolvido a partir da leitura e interpretação do mapa mental e do artigo referenciados: "A Novel Zero-Trust Identity Framework for Agentic AI_ Decentralized Authentication and Fine-Grained Access Control - MindMeister Mapa mental". As ideias principais extraídas incluem:
- descentralização de identidades (DID),
- autenticação distribuída para agentes,
- políticas de acesso finas e contextuais,
- princípios zero-trust aplicados a interações entre agentes.

**Estrutura do Repositório**

- `hacker.py` — script(s) auxiliar(es) para testes rápidos.
- `mas_core/` — núcleo do sistema multiagente (agentes, credenciais, configuração do LLM, tarefas, ferramentas).
- `server/` — serviço web/API para expor rotas e modelos.
- `shared/` — configurações compartilhadas e constantes.
- `did_registry/` — exemplos de registros DID e mapas de políticas.
- `requirements.txt` — dependências Python.

**Como usar (rápido)**

1. Crie um ambiente virtual Python e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Executar o núcleo ou servidor (exemplos):

```bash
python3 mas_core/main.py   # iniciar componentes do agente (se presente)
python3 server/main.py     # iniciar API/servidor (se aplicável)
```

Observação: os pontos de entrada podem variar conforme o fluxo de pesquisa; verifique os módulos `mas_core/main.py` e `server/main.py` para detalhes.

**O que foi implementado neste protótipo**

- Estrutura modular para agentes e credenciais (`mas_core/`).
- Exemplo de registros DID em `did_registry/` para simular identidades descentralizadas.
- Componentes de integração de modelo (LLM) e tarefas automatizadas para agentes.

**Limitações e escopo**

Este repositório é uma prova de conceito acadêmica e de investigação — não é um produto pronto para produção. O foco está em testar ideias do artigo e gerar material e resultados para apoiar a candidatura à bolsa de pesquisa.

**Referência (leitura base)**

"A Novel Zero-Trust Identity Framework for Agentic AI_ Decentralized Authentication and Fine-Grained Access Control - MindMeister Mapa mental"

**Contato**

Para mais detalhes ou discussões sobre o experimento, referir-se ao autor do repositório ou abrir uma issue neste repositório.

**Licença**

Material para fins de pesquisa; incluir licença conforme necessário pelo proponente.
