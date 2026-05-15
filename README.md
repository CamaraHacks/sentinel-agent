# Sentinel Agent

## Tese

**Kernels híbridos determinístico-probabilísticos são a próxima evolução de sistemas operacionais.**

O kernel é cego a contexto. O agente fecha esse loop.

```
┌─────────────────────────────────────────────────────────┐
│                   HYBRID OS (HOS)                        │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────────────┐   ┌──────────────────────────┐│
│  │  KERNEL DETERMINÍSTICO│   │  AGENTE PROBABILÍSTICO   ││
│  │  (Linux)              │   │  (Sentinel + SLM)        ││
│  │                       │   │                          ││
│  │  - Syscalls           │◄──│  - Lê /proc, sysfs       ││
│  │  - Scheduler          │   │  - Observa padrões       ││
│  │  - Memory mgmt        │──►│  - Infere contexto        ││
│  │  - cgroups            │   │  - Decide ações          ││
│  │                       │   │  - Atua via cgroups,     ││
│  │  Regras. Garantias.   │   │    systemd, signals       ││
│  │  Correção.            │   │                          ││
│  │                       │   │  Heurísticas. Adaptação.  ││
│  │                       │   │  Julgamento.             ││
│  └──────────────────────┘   └──────────────────────────┘│
│                                                          │
│  "O kernel garante que o sistema está correto.           │
│   O agente decide o que fazer quando não está."          │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## Arquitetura

```
┌─────────────────────────────────────────────────────────┐
│                   SENTINEL AGENT                         │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐    ┌──────────────┐                  │
│  │   SENSORS    │───▶│  COGNITION   │                  │
│  │  /proc       │    │  (Ollama)    │                  │
│  │  sysfs       │    │  SLM local   │                  │
│  └──────────────┘    └──────┬───────┘                  │
│                             │                           │
│                             ▼                           │
│                      ┌──────────────┐                  │
│                      │  ACTUATORS   │                  │
│                      │  cgroups     │                  │
│                      │  systemd     │                  │
│                      │  signals     │                  │
│                      └──────────────┘                  │
│                                                          │
│  Interface: Terminal (stdout / rich TUI)                 │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## Stack

| Camada | Tecnologia | Uso |
|---|---|---|
| **Linguagem** | Python 3.x | Prototipagem rápida |
| **IA Local** | Ollama (SLM) | Inferência local, offline-first |
| **Interface** | stdout / Rich | Terminal nativo, TUI opcional |
| **Ambiente** |  | Rolling release |
| **Container** | Docker (M0.2+) | Deployment |

---

## Milestones

Cada milestone prova uma afirmação da tese.

| Milestone | Afirmação | Quando | Estimativa |
|---|---|---|---|
| **M0: Detecção** | O agente consegue ver o kernel com fidelidade | Maio 2026 | 2-3h |
| **M1: Diferenciação** | O agente distingue padrão normal de anomalia | Junho 2026 | 8-12h |
| **M2: Ação** | O agente atua sobre o kernel com segurança | Julho 2026 | 12-16h |
| **M3: Identidade** | O agente mantém contexto e sabe que é parte do kernel | Agosto 2026 | 16-20h |

Ver: [[milestones.md]]

---

## Uso

```bash
sentinel watch               # Observa e reporta no terminal
sentinel watch --interactive # Sugere ações e pede confirmação
sentinel watch --quiet       # Só alerta quando crítico
sentinel watch --help        # Modos e opções
```

---

## Documentos

- [[sentinel_agent_vision.md]] — Visão completa e tese
- [[milestones.md]] — Detalhamento dos milestones
- [[progress/]] — Progresso semanal

---

## Status

| Campo | Valor |
|---|---|
| **Milestone atual** | M0 — O Observador |
| **Progresso** | 0% (planejamento concluído) |
| **Próximo** | Implementar `sentinel_0.py` após Drill Conceito 8 |
| **Bloqueios** | Nenhum |

---

## Histórico

| Data | Evento |
|---|---|
| 2026-04-12 | Projeto criado como CORE |
| 2026-05-04 | Pivot: Hybrid Kernel Architecture, terminal como interface |
| 2026-05-04 | BT-7274 absorvido — teoria incorporada à visão |
