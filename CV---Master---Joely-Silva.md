# **Joely Silva**

**Arquiteto de IA Generativa e Desenvolvedor Full Stack | Agentes · RAG · Java/Spring · React**

sjoely131@gmail.com · +55 (88) 98152-2648 · linkedin.com/in/joely-silva · medium.com/@sjoely131
Juazeiro do Norte/CE · 100% remoto

## RESUMO

Sou desenvolvedor de IA e de software com 4 anos e 7 meses de experiência, hoje na Sensedia, onde respondo por agentes em produção e pela fundação de IA da empresa. Construo arquiteturas agênticas com LangGraph e LangChain, RAG segmentado e guardrails, e também APIs e microsserviços em Java/Spring Boot e Node, com front em React e Angular. Levo a solução até a operação: documento a decisão, meço custo e monitoro o que entrego.

## EXPERIÊNCIA

### Desenvolvedor de IA — Sensedia (mar/2026 – atual)

- Arquitetei fluxos multiagente em **LangGraph** com contexto isolado por nó, o que levou a geração de contratos de **~3h para 5min**.
- Redesenhei o RAG de triagem: a primeira versão, em **LangChain**, estourava **1M+ tokens por consulta**; passei a recuperar por domínio, com metadados e **ChromaDB**, e mantive humano no loop.
- Trabalhei no **AI Gateway** com clientes de grande porte em varejo, saúde, energia e tecnologia: governança, proteção e gestão de uso de LLMs e agentes.
- Sou a referência interna do **OpenCode** (agente de codificação): onboarding de usuários, credenciais OCI, plugin que conecta o editor ao modelo e aos MCPs corporativos, e broker de tokens via **Keycloak** com Token Exchange para MCP´s variados, sem credencial exposta.
- Projetei o **MCP de métricas de suporte** (SLA, backlog, CSAT, somente leitura, com anonimização LGPD) para uso dentro do OpenCode.
- Conduzi **dojos** de OpenCode (público técnico e CS) e onboarding recorrente, com feedback de clareza e didática.
- Implantei **LLMOps**: versionamento de prompt, avaliação de respostas, fallback determinístico e controle de custo e latência.
- Defini a governança de IA: rastreabilidade, proteção contra prompt injection, segredos em Vault e humano nas decisões com efeito.
- Desenvolvo em **Python e TypeScript**; POCs comparando OpenAI, Gemini e Claude; modelos self-hosted em produção.
- Processo: spec-driven development, TDD, testes end-to-end, C4 e ADR; code review e mentoria.

### Desenvolvedor de Software — Sensedia (nov/2024 – mar/2026)

- Atuei em squad de consultoria para uma multinacional do setor óptico: **APIs REST na plataforma Sensedia** (API Manager, interceptors e adapters), com cerca de 100 cards entregues em rastreabilidade de pedidos, gestão de pedidos, analytics e Dev Portal.
- Construí **APIs REST e microsserviços** com **Java 17+ e Spring Boot**, com contratos versionados.
- Implementei um **microsserviço com MongoDB** para persistência de documentos.
- Integrei sistemas com mensageria, idempotência, cache e resiliência (retry, circuit breaker).
- Montei o **CI/CD** com testes em JUnit e Mockito, SOLID, **Docker** e **Kubernetes (OKE na OCI)**.
- Projetei o **pipeline de logs do gateway** na AWS: S3 imutável, extração, Parquet e Glue, por **menos de US$ 100/ano**.
- Implantei observabilidade e segurança: logs estruturados, métricas, tracing, autenticação e autorização; revisão de segurança de APIs, ofuscação de dados e MFA.

### Desenvolvedor Backend & Suporte Técnico — Ubots (abr/2024 – nov/2024)

- Mantive backend em **Java/Spring Boot** com testes unitários em JUnit e Mockito.
- Desenvolvi frontend em **React** e **Angular (versão legada)**.
- Liderei, com um estagiário, a criação do **fluxo de criação, edição e exclusão de templates da Meta**, integrado direto à plataforma. Antes, cada cadastro de template era um chamado de suporte que exigia uma pessoa dedicada; o fluxo liberou essa pessoa para outros tickets e reduziu a carga do time.

### Assistente de Desenvolvimento & Suporte — Ubots (mai/2023 – abr/2024)

- Participei da **migração do broker da WhatsApp Cloud API** para o backend nativo, do desenho à produção, com C4, padrão Adapter e filas.
- Adotei **test-first com JUnit e Spock**, reduzindo o tempo de diagnóstico de incidentes.

### Estagiário de Suporte Técnico — Ubots (nov/2022 – mai/2023)

- Construí integrações em JavaScript com Google Scripts e Zendesk a partir dos tickets.
- Criei integrações de custo para outros times, consolidando indicadores de consumo.

### Estagiário Voluntário de Suporte de Software — NexTI (abr/2022 – nov/2022)

- Desenvolvi backend com Python e PostgreSQL e padronizei ambientes com Docker.

## PROJETOS

**Trama** — Construí do zero uma plataforma de inteligência narrativa em produção: FastAPI, React/TypeScript, PostgreSQL + pgvector, LangChain/LangGraph, Celery/Redis e deploy em OCI. 121 commits.

**ListCompry** — Construí uma lista de compras e comparação de preços em produção: Node/Fastify + Prisma e PostgreSQL na API, Flutter no app, React no painel, com IA em LangChain e function calling read-only.

**FormulaLab** — Construí uma plataforma de análise de dados com IA em React/TS, n8n e Gemini, com model routing por complexidade e custo. 101 commits.

**CACD Forecast AI** — Conduzi uma pesquisa com backtesting temporal: 5.863 registros, 96,4% da 1ª fase com gabarito, 9 folds e 4 baselines. Precision@K 0,82 (Markov) e 0,90 com TF-IDF.

## COMPETÊNCIAS

- **IA generativa:** agentes e multiagente, LangGraph, LangChain, RAG, MCP, tool calling, embeddings, bancos vetoriais (Chroma, pgvector), prompt engineering, avaliação de respostas, LLMOps, guardrails.
- **Linguagens:** Python, Java 17+, TypeScript, JavaScript, Groovy, SQL.
- **Backend:** FastAPI, Spring Boot, Node/Fastify, APIs REST, microsserviços, mensageria, idempotência, resiliência.
- **Frontend:** React, TypeScript, Angular (legado), HTML, CSS.
- **Dados:** PostgreSQL, Oracle, MySQL, MongoDB, BigQuery, Parquet, S3, Glue.
- **Infra:** AWS, OCI, Docker, Kubernetes (OKE), CI/CD, Vault, observabilidade.
- **Práticas:** SOLID, DDD, Clean Architecture, C4, ADR, TDD, Scrum.

## FORMAÇÃO

- Pós-graduação lato sensu em Engenharia de Software — Faculdade Descomplica (concluída em fev/2026)
- Bacharelado em Sistemas de Informação — UNIFAP, Centro Universitário Paraíso (2021–2025)

## CERTIFICAÇÕES

- **AWS Certified AI Practitioner** (AIF-C01, 25/10/2026, score 750)
- **AWS SimuLearn — AI Practitioner** (training badge) — credly.com/badges/ef9f18ad-d7ac-42f1-bd29-ec2479892f65/public_url
- **Oracle Agentic AI Certified Foundations Associate** — catalog-education.oracle.com/pls/certview/sharebadge?id=F47762BD88630CD63CFF2AA95F0F039906A1E1872CDC266F071A800F24CCEB68
- **Oracle Cloud Infrastructure Certified AI Foundations Associate** — catalog-education.oracle.com/pls/certview/sharebadge?id=70567DCB43963B732DB1014412EF1EE7AE3B12D609A55625CABDA542604041A3
- **Oracle AI Database Certified Foundations Associate** — catalog-education.oracle.com/pls/certview/sharebadge?id=60015395FC203641E4F6681EE9D36B25AF1770C827C2D2D992F8F5CB9B2D6111
- **Google Cloud Generative AI Leader** (2026)
- **Google Cloud Skills Boost** — 5 badges de IA generativa: agentes, apps, cenário, conceitos básicos e além do chatbot (skills.google/public_profiles/89ffaf84-d28d-4ffa-8b49-b3d4cece6e9c)

Perfis: credly.com/users/joely-silva.cdc50246 · skillsprofile.skillbuilder.aws/user/joely-sensedia

## IDIOMAS

Português nativo · inglês avançado · espanhol intermediário
