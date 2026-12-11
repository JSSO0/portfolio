# -*- coding: utf-8 -*-
"""Gera portfolio-joely-en.html traduzindo o HTML PT por substituição de strings exatas."""
import io, os, re

SRC = r'C:\Users\sjoel\Desktop\Projetos\portfolio\index.html'
OUT = r'C:\Users\sjoel\Desktop\Projetos\portfolio\portfolio-joely-en.html'

PAIRS = [
    ("Foto de perfil de Joely Silva", "Joely Silva's profile photo"),
    ("Retrato de Joely Silva", "Portrait of Joely Silva"),

    # head e metadados
    ("Portfólio de Joely Silva, arquiteto de IA generativa e desenvolvedor full stack. Agentes em produção, RAG em escala, OpenCode, Trama e ListCompry.",
     "Portfolio of Joely Silva, generative AI architect and full stack developer. Agents in production, RAG at scale, OpenCode, Trama and ListCompry."),
    ("Agentes em produção, RAG em escala e a base que faz o time inteiro usar IA. Trajetória, projetos, stack e certificações.",
     "Agents in production, RAG at scale and the foundation that gets the whole team using AI. Timeline, projects, stack and certifications."),
    ("Joely Silva · Arquiteto de IA generativa", "Joely Silva · Generative AI Architect"),
    ("Arquiteto de IA generativa e desenvolvedor full stack", "Generative AI architect and full stack developer"),
    ('content="pt_BR"', 'content="en_US"'),
    ('lang="pt-BR"', 'lang="en"'),

    # navegação e utilidades
    ("Pular para o conteúdo", "Skip to content"),
    ("Joely Silva, início", "Joely Silva, home"),
    ("Seções do portfólio", "Portfolio sections"),
    ("Juazeiro do Norte, CE · 100% remoto", "Juazeiro do Norte, Ceará, Brazil · 100% remote"),
    ("Portfólio · 2026", "Portfolio · 2026"),
    (">Sobre<", ">About<"),
    (">Trajetória<", ">Timeline<"),
    (">Projetos<", ">Projects<"),
    (">Stack<", ">Stack<"),
    (">Publicações<", ">Publications<"),
    (">Contato<", ">Contact<"),

    # hero
    ("Arquiteto de IA generativa e desenvolvedor full stack. Construo agentes em produção, RAG em escala e a base que faz o time inteiro usar IA.",
     "Generative AI architect and full stack developer. I build agents in production, RAG at scale and the foundation that gets the whole team using AI."),
    ("4 anos e 7 meses de experiência. Na Sensedia, levei a geração de contratos de 3 horas para 5 minutos, reduzi o RAG de 1M+ tokens por consulta para 5 minutos e construí a base que liga o time ao OpenCode.",
     "4 years and 7 months of experience. At Sensedia I took contract generation from 3 hours to 5 minutes, cut a RAG flow from 1M+ tokens per query to 5 minutes and built the foundation that connects the team to OpenCode."),
    ("Falar comigo", "Get in touch"),
    ("Ver projetos", "See projects"),
    ("Currículo", "Résumé"),
    ("Juazeiro do Norte, CE", "Juazeiro do Norte, Ceará"),
    ("100% remoto", "100% remote"),
    ("Sensedia · Time de IA", "Sensedia · AI team"),
    ("Agentes, RAG, OpenCode", "Agents, RAG, OpenCode"),
    ("Números da trajetória", "Career numbers"),
    ("para gerar contratos, com fluxo multiagente em LangGraph.", "to generate contracts, with a multiagent flow in LangGraph."),
    ("de RAG por consulta, com recuperação por domínio.", "of RAG per query, retrieving by domain."),
    ("de tokens por dia na plataforma interna que ajudei a construir.", "tokens per day on the internal platform I helped build."),

    # sobre
    ("Do suporte a agentes em produção.", "From support desk to agents in production."),
    ("Sensedia, Time de IA. Agentes, OpenCode e fundação de IA.", "Sensedia, AI team. Agents, OpenCode and the AI foundation."),
    ("Contratos em 5min, RAG de 1M+ tokens em 5min e 10 bi de tokens/dia.", "Contracts in 5min, RAG from 1M+ tokens down to 5min and 10bn tokens per day."),
    ("Autenticação para agentes, convenções do editor e OpenCode.", "Authentication for agents, editor conventions and OpenCode."),
    ("2 produtos em produção, 5 certificações em destaque e 5 artigos.", "2 products in production, 5 highlighted certifications and 5 articles."),
    ("Sou arquiteto de IA generativa e desenvolvedor full stack, de Juazeiro do Norte, Ceará, trabalhando 100% remoto.",
     "I am a generative AI architect and full stack developer from Juazeiro do Norte, Ceará, working fully remote."),
    ("Comecei no suporte e no dado, passei pelo backend e cheguei em IA. Essa ordem importa: aprendi a operar sistema que já existe antes de desenhar o novo. Hoje construo fluxos multiagente em LangGraph, RAG segmentado com ChromaDB e a base que faz o time usar IA, da autenticação de agentes às convenções do OpenCode.",
     "I started in support and data, moved through backend and ended up in AI. The order matters: I learned to operate systems that already exist before designing new ones. Today I build multiagent flows in LangGraph, domain segmented RAG with ChromaDB and the foundation that gets the team using AI, from agent authentication to OpenCode conventions."),
    ("Gosto de levar a solução até o fim: entender o processo, construir, testar, medir e monitorar. Também ensino o que faço: conduzi dojos de OpenCode, reuni mais de 200 pessoas em uma sessão online e publico artigos sobre agentes, RAG e prompting.",
     "I like to carry the solution to the end: understand the process, build, test, measure and monitor. I also teach what I do: I ran OpenCode dojos, gathered more than 200 people in one online session and publish articles on agents, RAG and prompting."),

    # trajetória
    ("Trabalho e projetos no mesmo fio.", "Work and projects on the same thread."),
    ("De 2022 a hoje, trabalho e projeto lado a lado. Clique em um marco para abrir os detalhes, o resultado e a stack.",
     "From 2022 to today, jobs and projects side by side. Click a milestone to open the details, the result and the stack."),
    ("12 marcos · 6 trabalhos · 6 projetos", "12 milestones · 6 jobs · 6 projects"),
    ("6 trabalhos na trajetória", "6 jobs across the timeline"),
    ("6 projetos na trajetória", "6 projects across the timeline"),
    ('filterName = { all: "Tudo", work: "Trabalho", project: "Projetos" }', 'filterName = { all: "All", work: "Work", project: "Projects" }'),
    ('aria-pressed="false">Tudo<', 'aria-pressed="false">All<'),
    ('data-filter="work" aria-pressed="false">Trabalho<', 'data-filter="work" aria-pressed="false">Work<'),
    ('data-filter="project" aria-pressed="false">Projetos<', 'data-filter="project" aria-pressed="false">Projects<'),
    (">Hoje<", ">Today<"),
    ("a 2023 · Ubots · NexTI", "to 2023 · Ubots · NexTI"),
    ("Sensedia › Ubots", "Sensedia › Ubots"),

    # meses
    ("mar 2026", "Mar 2026"),
    ("nov 2026", "Nov 2026"),
    ("set 2026", "Sep 2026"),
    ("ago 2026", "Aug 2026"),
    ("nov 2024", "Nov 2024"),
    ("abr 2024", "Apr 2024"),
    ("mai 2023", "May 2023"),
    ("nov 2022", "Nov 2022"),
    ("abr 2022", "Apr 2022"),

    # cargos
    ("Desenvolvedor de IA", "AI Developer"),
    ("Desenvolvedor de Software", "Software Developer"),
    ("Desenvolvedor Backend", "Backend Developer"),
    ("Assistente de Desenvolvimento", "Development Assistant"),
    ("Estagiário de Suporte", "Support Intern"),

    ("Inteligência narrativa", "Narrative intelligence"),
    (">Estagiário<", ">Intern<"),
    (">currículo<", ">résumé<"),

    ('<span class="tl-kind">Trabalho</span>', '<span class="tl-kind">Work</span>'),
    ('<dt>Modelo</dt>', '<dt>Model</dt>'),
    ('<dt>Agora</dt>', '<dt>Now</dt>'),
    ('<dt>Foco</dt>', '<dt>Focus</dt>'),
    ('<span>Agora</span>', '<span>Now</span>'),
    ('href="#contato">Contato', 'href="#contato">Contact'),

    # timeline 2026
    ("Sensedia · agentes em produção, OpenCode e fundação de IA", "Sensedia · agents in production, OpenCode and the AI foundation"),
    ("Arquitetei agentes que hoje rodam em produção e construí a base que faz o time inteiro usar IA. Também atuo no AI Gateway com clientes de grande porte em varejo, saúde, energia e tecnologia.",
     "I architected agents that run in production today and built the foundation that gets the whole team using AI. I also work on the AI Gateway with large clients in retail, health, energy and technology."),
    ("Arquitetei fluxos multiagente em LangGraph com contexto isolado por nó. A geração de contratos caiu de cerca de 3 horas para 5 minutos.",
     "I architected multiagent flows in LangGraph with isolated context per node. Contract generation dropped from about 3 hours to 5 minutes."),
    ("Redesenhei o RAG de triagem: de mais de 1 milhão de tokens por consulta para 5 minutos, com recuperação por domínio, metadados e ChromaDB.",
     "I redesigned the triage RAG: from more than 1 million tokens per query to 5 minutes, retrieving by domain with metadata and ChromaDB."),
    ("Construí a camada de autenticação que deixa agentes acessarem ferramentas internas com OAuth e permissão mínima, sem ver o token.",
     "I built the authentication layer that lets agents reach internal tools with OAuth and least privilege, without ever seeing the token."),
    ("Também construí a API de convenções e o plugin que ligam o editor ao modelo e aos MCPs, além do broker de tokens via Keycloak.",
     "I also built the conventions API and the plugin that connect the editor to the model and the MCP servers, plus the token broker through Keycloak."),
    ("Sou a referência interna do OpenCode: onboarding, credenciais OCI, plugin, MCP de métricas de suporte e dojos. O case CDE teve 100% de sucesso.",
     "I am the internal reference for OpenCode: onboarding, OCI credentials, plugin, support metrics MCP and dojos. The CDE case had 100% success."),
    ("Desenhei o agente de Service Desk para o Monitoramento Regulatório do Open Finance, com classificação no Zendesk e sugestão de resposta.",
     "I designed the Service Desk agent for Open Finance regulatory monitoring, with Zendesk classification and suggested replies."),
    ("Implantei LLMOps: versionamento de prompt, avaliação de respostas, fallback determinístico e controle de custo e latência.",
     "I implemented LLMOps: prompt versioning, response evaluation, deterministic fallback and cost and latency control."),

    # timeline 2026 projetos
    ("Jogo de escolhas com IA-personagem", "Choice driven game with an AI character"),
    ("Você é o Destino. Uma IA-personagem decide por moralidade, e cada escolha muda o que ela entende como certo.",
     "You are Fate. An AI character decides by morality, and every choice changes what it understands as right."),
    ("Conceito em definição.", "Concept in progress."),
    ("Narrativa", "Narrative"),
    ("Inteligência narrativa em produção", "Narrative intelligence in production"),
    ("O autor escreve por capítulos. A IA lê cada um, constrói o grafo vivo da obra e avisa quando algo contradiz o que já foi estabelecido.",
     "The author writes chapter by chapter. The AI reads each one, builds the living graph of the work and warns when something contradicts what was already established."),
    ("Ela não escreve no lugar do autor. Ela lembra por ele.", "It does not write in the author's place. It remembers for them."),
    ("Minha parte: produto inteiro, API em FastAPI, PostgreSQL com pgvector, pipeline em LangGraph e app em React/TypeScript.",
     "My part: the whole product, FastAPI API, PostgreSQL with pgvector, LangGraph pipeline and a React/TypeScript app."),
    ("Lista de compras inteligente em produção", "Smart shopping list in production"),
    ("Planeja a feira com orçamento, lê o QR da NFC-e e confere, em reais, o que estava no plano e o que saiu dele.",
     "Plans the grocery run with a budget, reads the Brazilian e-receipt QR code and checks, in reais, what stayed in the plan and what did not."),
    ("Minha parte: API Node/Fastify com Prisma e PostgreSQL, painel React, app Flutter e IA em LangChain.",
     "My part: Node/Fastify API with Prisma and PostgreSQL, React dashboard, Flutter app and the AI layer in LangChain."),
    ("A IA usa function calling somente-leitura, sem alterar dado do usuário.", "The AI uses read only function calling and never changes user data."),
    ("Extrator Padrões", "Pattern Extractor"),
    ("Livros em resumos estruturados", "Books into structured summaries"),
    ("Pipeline que transforma livros em resumos estruturados via LLM, com map-reduce para textos longos.",
     "Pipeline that turns books into structured summaries with an LLM, using map-reduce for long texts."),
    ("Cache idempotente para não pagar duas vezes pelo mesmo trecho.", "Idempotent cache so the same passage is never paid for twice."),
    ("Saída organizada por padrões, pronta para consulta.", "Output organised by patterns, ready to query."),
    ("Pipeline", "Pipeline"),
    ("Pesquisa com backtesting temporal", "Research with temporal backtesting"),
    ("Modelo de previsão para a primeira fase do CACD, avaliado com backtesting temporal para não olhar o futuro.",
     "Forecast model for the first stage of CACD, evaluated with temporal backtesting so it never looks at the future."),
    ("5.863 registros no conjunto de avaliação.", "5,863 records in the evaluation set."),
    ("96,4% de gabarito na 1ª fase e Precision@K de 0,82 (Markov) e 0,90 com TF-IDF.",
     "96.4% agreement on the first stage and Precision@K of 0.82 (Markov) and 0.90 with TF-IDF."),
    ("Pesquisa", "Research"),
    ("Análise de dados com IA · 101 commits", "Data analysis with AI · 101 commits"),
    ("Construí do zero uma plataforma de análise de dados com IA em React/TS, n8n e Gemini.",
     "I built from scratch a data analysis platform with AI in React/TS, n8n and Gemini."),
    ("Model routing por complexidade e custo, para escolher o modelo certo em cada tarefa.",
     "Model routing by complexity and cost, choosing the right model for each task."),
    ("101 commits, do fluxo de dados à interface.", "101 commits, from the data flow to the interface."),

    # timeline 2024
    ("Sensedia · Squad Essilor", "Sensedia · Essilor squad"),
    ("APIs REST e microsserviços no squad que atendia a EssilorLuxottica no projeto Essilor Conecta, do pedido óptico à entrega.",
     "REST APIs and microservices in the squad serving EssilorLuxottica on the Essilor Conecta project, from optical orders to delivery."),
    ("Cerca de 100 cards no Jira, entre rastreabilidade de pedidos, gestão de pedidos, analytics, segurança e Dev Portal.",
     "About 100 Jira cards across order traceability, order management, analytics, security and Dev Portal."),
    ("Integração Opticlick, APIs de Adapters e Configuração, laboratórios OG e canais Centro Visão e Optisoul.",
     "Opticlick integration, Adapter and Configuration APIs, OG labs and the Centro Visão and Optisoul channels."),
    ("Pipeline de logs do gateway na AWS por menos de US$ 100 por ano.", "Gateway log pipeline on AWS for less than US$ 100 per year."),
    ("Java 17+, Spring Boot, Docker, Kubernetes, CI/CD e observabilidade.", "Java 17+, Spring Boot, Docker, Kubernetes, CI/CD and observability."),
    ("Backend em Java/Spring, com React e Angular no front. Também trabalhei na migração de banco relacional para analítico por volume.",
     "Backend in Java/Spring, with React and Angular on the front end. I also worked on the migration from relational to analytical database driven by volume."),
    ("Com um estagiário, liderei o fluxo de criação, edição e exclusão de templates da Meta integrado à plataforma.",
     "With one intern, I led the build of the Meta template create, edit and delete flow integrated into the platform."),
    ("Antes, cada cadastro era um chamado de suporte com uma pessoa dedicada. O fluxo liberou essa pessoa para outros tickets e reduziu a carga do time.",
     "Before, every registration was a support ticket with one dedicated person. The flow freed that person for other tickets and reduced the team's load."),

    # timeline 2022-2023
    ("Participei da migração do broker da WhatsApp Cloud API para o backend nativo.",
     "I took part in migrating the WhatsApp Cloud API broker to the native backend."),
    ("Desenho com C4, padrão Adapter e filas.", "Design with C4, Adapter pattern and queues."),
    ("Integrações em JavaScript com Google Scripts e Zendesk, no apoio ao time de suporte.",
     "JavaScript integrations with Google Scripts and Zendesk, supporting the support team."),
    ("Backend em Python e PostgreSQL, com ambientes em Docker.", "Backend in Python and PostgreSQL, with environments in Docker."),

    # projetos em produção
    ("Projetos em produção", "Projects in production"),
    ("Dois produtos no ar, construídos de ponta a ponta.", "Two products live, built end to end."),
    ("Produto, API, dados, IA e interface. Nos dois casos a IA sugere e explica; ela não decide pelo usuário.",
     "Product, API, data, AI and interface. In both cases the AI suggests and explains; it does not decide for the user."),
    ("Construí do zero a Trama, plataforma de inteligência narrativa em produção. O autor escreve por capítulos; a IA lê cada um, constrói o grafo vivo da obra (personagens, locais, objetos, eventos) e avisa quando algo contradiz o que já foi estabelecido. Ela não escreve no seu lugar: ela lembra por você.",
     "I built Trama from scratch, a narrative intelligence platform in production. The author writes chapter by chapter; the AI reads each one, builds the living graph of the work (characters, places, objects, events) and flags when something contradicts what was already established. It does not write for you: it remembers for you."),
    ("Minha parte:", "My part:"),
    ("produto inteiro, API em FastAPI, PostgreSQL com pgvector, pipeline em LangGraph para extração e checagem de consistência, análise incremental por capítulo e app em React/TypeScript. 121 commits.",
     "the whole product, FastAPI API, PostgreSQL with pgvector, LangGraph pipeline for extraction and consistency checks, incremental analysis per chapter and a React/TypeScript app. 121 commits."),
    ("Abrir site ao vivo", "Open live site"),
    ("Feira inteligente", "Smart grocery"),
    ("Construí a ListCompry, lista de compras inteligente em produção. Planeja a feira com orçamento, lê o QR da NFC-e e confere, em reais, o que estava no plano e o que saiu dele.",
     "I built ListCompry, a smart shopping list in production. It plans the grocery run with a budget, reads the Brazilian e-receipt QR code and checks, in reais, what stayed in the plan and what did not."),
    ("API Node/Fastify com Prisma e PostgreSQL, painel em React, app em Flutter e a camada de IA em LangChain com function calling somente-leitura.",
     "Node/Fastify API with Prisma and PostgreSQL, React dashboard, Flutter app and the AI layer in LangChain with read only function calling."),

    # desenvolvimento
    ("Projetos em desenvolvimento", "Projects in progress"),
    ("Ideias que já viraram escopo, pesquisa ou código.", "Ideas that already became scope, research or code."),
    ("Do experimento ao produto: o que já está rodando, o que está em pesquisa e o que ainda é conceito.",
     "From experiment to product: what is running, what is under research and what is still a concept."),
    ("2025 · 101 commits", "2025 · 101 commits"),
    ("Plataforma de análise de dados com IA em React/TS, n8n e Gemini, com model routing por complexidade e custo.",
     "Data analysis platform with AI in React/TS, n8n and Gemini, with model routing by complexity and cost."),
    ("Pipeline em uso", "Pipeline in use"),
    ("Livros viram resumos estruturados com map-reduce e cache idempotente, para não pagar duas vezes pelo mesmo trecho.",
     "Books become structured summaries with map-reduce and idempotent cache, so the same passage is never paid for twice."),
    ("Spec v0.1", "Spec v0.1"),
    ("Concursos", "Exams"),
    ("Edital vira jogos, provas e painel do professor. Produto B2B para cursinhos, com spec v0.1 e unit economics definidos.",
     "A public exam notice becomes games, mock tests and a teacher dashboard. B2B product for prep schools, with a v0.1 spec and defined unit economics."),
    ("Educação", "Education"),
    ("Projeto Unicórnio", "Unicorn Project"),
    ("Radar de dores e uso de IA por setor. 8 setores, 2.103 sinais e 35 ideias qualificadas para avaliar o que vale construir.",
     "Radar of pain points and AI adoption by sector. 8 sectors, 2,103 signals and 35 qualified ideas to judge what is worth building."),
    ("Conceito", "Concept"),

    # stack
    ("O que eu uso, separado por contexto.", "What I use, split by context."),
    ("A stack do trabalho é a que já passou por produção. A dos projetos pessoais é onde testo o que vem depois.",
     "The work stack is the one that already went through production. The personal one is where I test what comes next."),
    ("No trabalho · Sensedia", "At work · Sensedia"),
    ("Linguagens e frameworks", "Languages and frameworks"),
    ("Infra e operação", "Infra and operations"),
    ("Observabilidade", "Observability"),
    ("Nos projetos pessoais", "In personal projects"),
    ("Cache idempotente", "Idempotent cache"),
    ("Model routing", "Model routing"),
    ("Práticas", "Practices"),
    ("Code review", "Code review"),
    ("Spec-driven development", "Spec driven development"),

    # certificações
    ("Certificações e badges", "Certifications and badges"),
    ("Cinco credenciais em destaque.", "Five highlighted credentials."),
    ("Duas da AWS e três da Oracle. Cada cartão abre a verificação oficial ou o perfil que reúne as credenciais.",
     "Two from AWS and three from Oracle. Each card opens the official verification or the profile that gathers the credentials."),
    ("AIF-C01 · out/2026 · score 750", "AIF-C01 · Oct 2026 · score 750"),
    ("Ver perfil AWS", "See AWS profile"),
    ("SimuLearn · AI Practitioner", "SimuLearn · AI Practitioner"),
    ("Training badge · Credly", "Training badge · Credly"),
    ("Ver no Credly", "See on Credly"),
    ("Oracle University · credencial digital", "Oracle University · digital credential"),
    ("Verificar credencial", "Verify credential"),
    ("Oracle Cloud Infrastructure · credencial digital", "Oracle Cloud Infrastructure · digital credential"),
    ("Oracle Database · credencial digital", "Oracle Database · digital credential"),
    ("Perfis completos em", "Full profiles on"),
    ("AWS Skill Builder", "AWS Skill Builder"),
    (". Também no", ". Also in the"),
    (": Google Cloud Generative AI Leader (2026) e 5 badges de IA generativa.", ": Google Cloud Generative AI Leader (2026) and 5 generative AI badges."),

    # publicações
    ("O que aprendi, escrito e publicado.", "What I learned, written and published."),
    ("Quatro resumos comentados no LinkedIn e um artigo no Medium sobre agentes, RAG e prompting.",
     "Four commented summaries on LinkedIn and one article on Medium about agents, RAG and prompting."),
    ("LinkedIn · em destaque", "LinkedIn · featured"),
    ("Resumo comentado: multiagente é arquitetura, plataforma é o que sobra",
     "Commented summary: multiagent is architecture, the platform is what remains"),
    ("Dois livros sobre agentes e plataformas. Um dá o catálogo de padrões para dividir o problema; o outro mostra que a maior parte do esforço continua sendo engenharia de software.",
     "Two books on agents and platforms. One gives the pattern catalogue to split the problem; the other shows that most of the effort is still software engineering."),
    ("No LinkedIn", "On LinkedIn"),
    ("Resumo comentado: o agente é o código em volta do modelo", "Commented summary: the agent is the code around the model"),
    ("O problema quase nunca é o modelo. Dois livros explicam que o agente é o modelo mais o harness, ou um LLM dentro de uma máquina de estados. A diferença decide a arquitetura.",
     "The problem is almost never the model. Two books explain that the agent is the model plus the harness, or an LLM inside a state machine. That difference decides the architecture."),
    ("Os 5 Princípios Universais de Prompting: Future-Proof Your AI", "The 5 Universal Prompting Principles: Future-Proof Your AI"),
    ("Dois livros de prompt, duas respostas para \"por que não funciona?\". Um começa pelo modelo mental; o outro traz cinco princípios: direção, formato, exemplos, avaliação e divisão do trabalho.",
     "Two prompt books, two answers to \"why doesn't it work?\". One starts from the mental model; the other brings five principles: direction, format, examples, evaluation and division of work."),
    ("Tive uma ideia genial. O mercado já tinha tido. Os livros já tinham corrigido.",
     "I had a brilliant idea. The market already had it. The books already fixed it."),
    ("Desenhei um agente que corrige bug sozinho, descobri que a ideia já existia (self-healing) e saí ganhando mesmo assim: o valor estava no caminho e no que os livros já tinham mapeado.",
     "I designed an agent that fixes bugs on its own, found out the idea already existed (self healing) and still came out ahead: the value was in the path and in what the books had already mapped."),
    ("HATEOAS Nunca Foi Inútil, Só Estava Esperando Pela IA", "HATEOAS Was Never Useless, It Was Waiting for AI"),
    ("Arquitetura que combina HATEOAS com agentes de IA e MCP: descoberta de serviços por hypermedia, servidores MCP como provedores de capacidade e agentes decidindo entre APIs.",
     "Architecture that combines HATEOAS with AI agents and MCP: service discovery through hypermedia, MCP servers as capability providers and agents deciding between APIs."),
    ("No Medium", "On Medium"),

    # contato e rodapé
    ("Vamos conversar.", "Let's talk."),
    ("Quer conversar sobre agentes em produção, RAG ou OpenCode? Respondo por e-mail ou telefone.",
     "Want to talk about agents in production, RAG or OpenCode? Reach me by email or phone."),
    ("Enviar e-mail", "Send email"),
    ("Ver currículo", "See résumé"),
    ("Telefone", "Phone"),
    ("Juazeiro do Norte, CE · remoto", "Juazeiro do Norte, Ceará · remote"),
    ("© 2026 Joely Silva · Feito em HTML, CSS e GSAP.", "© 2026 Joely Silva · Built with HTML, CSS and GSAP."),
]


def main():
    html = io.open(SRC, encoding='utf-8').read()
    # idioma e um link de troca no topo e no rodapé
    html = html.replace('lang="pt-BR"', 'lang="en"')
    html = html.replace('content="pt_BR"', 'content="en_US"')
    pairs = sorted(PAIRS, key=lambda p: -len(p[0]))
    for pt, en in pairs:
        html = html.replace(pt, en)
    # troca de idioma
    html = html.replace(
        'href="portfolio-joely-en.html" hreflang="en" lang="en" title="English version">EN',
        'href="./" hreflang="pt-BR" lang="pt-BR" title="Portuguese version">PT')
    io.open(OUT, 'w', encoding='utf-8').write(html)
    print('ok', OUT, len(html))
    # sobras em português
    left = re.findall(r'>([^<>]{6,})<', html[html.find('<body'):])
    sus = [s.strip() for s in left if re.search(r'[ãõáéíóúçêôâà]', s) and s.strip()]
    print('suspeitas:', len(sus))
    for s in sus[:25]:
        print('  |' + s)


main()
