# Portfólio — Joely Silva

Site pessoal. A copy (texto, links, badges e nota de design) está no memory bank:

`C:\Users\sjoel\Desktop\Projetos\memory-bank\Portfolio\Portfolio - Descrição do Site.md`

O brief para construir no open design:

`C:\Users\sjoel\Desktop\Projetos\memory-bank\Portfolio\Portfolio - Briefing do Site.md`

## Seções

1. Hero
2. Sobre
3. Timeline (trabalho + projetos)
4. Projetos em produção (Trama, ListCompry)
5. Projetos em desenvolvimento (Concursos, Extrator, Unicórnio, Fado)
6. Linguagens e stack
7. Certificações e badges
8. Perfis (Credly, AWS Skill Builder, LinkedIn, Medium)
9. Contato

## Arquivos

| Arquivo | O que é |
|---|---|
| `index.html` | Versão em português (principal, é a raiz do site) |
| `portfolio-joely-en.html` | Versão em inglês para o LinkedIn, gerada por `make_en.py` |
| `assets/profile.jpg` | Foto de perfil (900x900) |
| `assets/trama-cover.jpg` | Screenshot real da Trama (1265x720) |
| `assets/listcompry-cover.jpg` | Screenshot real do ListCompry (1905x855) |
| `assets/*.svg` | Favicons dos dois produtos |
| `assets/gsap.min.js`, `assets/ScrollTrigger.min.js` | Animação de scroll |

Troca de idioma: link `EN` no topo do PT e `PT` no topo do EN. Cada versão aponta para a outra.

O inglês é gerado por `python make_en.py`, que lê `index.html` e escreve `portfolio-joely-en.html`. Ao editar texto em português, rode de novo.

## Para construir no open design

- Timeline vertical com filtro `Tudo | Trabalho | Projetos`.
- Cards grandes para os dois projetos em produção, com screenshot e link ao vivo.
- Grid de badges clicáveis.
- Contato no topo e no rodapé.
