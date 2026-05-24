# Mind Sculptor - AI Marketing Agency Agents

Sistema multi-agente para automação de agência de marketing digital.

## Estrutura do Projeto

```
mind_sculptor/
├── agents/          # Agentes especializados
├── core/            # Núcleo do sistema (orquestrador, cliente manager)
├── clients/         # Gerenciamento de múltiplos clientes
├── utils/           # Utilitários
├── config/          # Configurações
├── data/            # Dados e storage
└── tests/           # Testes unitários
```

## Agentes Implementados

1. **Copywriter** - Criação de textos para imagens e posts
2. **Graphic Designer** - Criação de posts e conteúdo visual
3. **Video Editor** - Edição de vídeos
4. **Lead Prospector** - Prospecção de leads
5. **Customer Service** - Atendimento ao cliente
6. **Traffic Manager** - Campanhas Google Ads e Meta Ads
7. **Web Developer/Designer** - Desenvolvimento web
8. **Programmer** - Programação geral
9. **Branding Analyst** - Briefing e branding de marca

## Instalação

```bash
pip install -r requirements.txt
```

## Uso

```python
from mind_sculptor.core.agency import Agency

# Criar agência
agency = Agency()

# Adicionar cliente
agency.add_client("Cliente A", industry="tech")

# Executar agentes
agency.run_campaign(client_id="cliente_a", campaign_type="social_media")
```

## Requisitos

- Python 3.8+
- Conexão com APIs de IA (OpenAI, etc.)
