# Projeto: Sentinel Agent — Hybrid Kernel Architecture

> **Tese:** Kernels híbridos determinístico-probabilísticos são a próxima evolução de sistemas operacionais.

---

## Visão Geral

O Sentinel Agent é a **camada cognitiva de um sistema operacional híbrido**. Ele não monitora passivamente — ele entende que **é parte do kernel**.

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

O kernel é cego a contexto. Ele sabe que a CPU está a 95%, mas não sabe se é um backup legítimo ou um fork bomb. O agente probabilístico fecha esse loop: ele entende que suas decisões moldam o comportamento do sistema e que ele tem responsabilidade pelo resultado.

---

## Origens — BT-7274 Absorvido

O Sentinel é a evolução direta do **BT-7274: Agentic OS Embryo**, absorvido em 04/05/2026. O BT-7274 foi o primeiro experimento — um MVP weekend que validou a direção mas revelou que o escopo (VM Alpine, QEMU, OpenRC) era excessivo para a fluência atual.

**O que sobreviveu do BT-7274 e está incorporado aqui:**

### A Hipótese Original

> "Unix made text the universal protocol. The Sentinel explores if Natural Language is the next primitive."

A questão central: Language Models podem transitar de **aplicações sobre o SO** para se tornarem **primitivas dentro do SO** — assim como `io_uring` revolucionou I/O assíncrona com submission/completion queues de baixa latência, a inferência de SLM pode seguir um contrato similar: o processo enfileira uma requisição semântica, o kernel orquestra via subsistema de linguagem, o resultado retorna assincronamente.

### O Paradoxo do Determinismo

Este é o problema de pesquisa real:

| Lado | Natureza |
|---|---|
| **Kernel / SO** | Puramente determinístico e previsível |
| **SLM / Linguagem** | Probabilístico e não-determinístico |

**Pergunta:** Como garantir comportamento seguro e previsível num sistema onde as primitivas centrais são não-determinísticas?

Este paradoxo é o que diferencia o Sentinel de um simples "script de monitoramento com IA". Não é sobre alertar quando a CPU sobe — é sobre **como um sistema operacional incorpora uma camada probabilística sem perder suas garantias determinísticas**.

### O Agente Como Parte Inseparável do SO

Do BT-7274: "Agent identifying 'self' and 'others'." O agente não é um processo externo que observa. Ele é parte da anatomia do sistema operacional — o corpo que se auto-observa. A pergunta não é "o agente está rodando?" mas "o agente sobrevive a um reboot do kernel?" "conceito de auto-percepção" nome para processos perceptron

---

## Arquitetura (Sensors → Cognition → Actuators)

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

### 1. Camada de Sensores (Sistema Nervoso)
- Métricas de baixo nível via `/proc`, `sysfs`
- Telemetria de CPU, memória, processos, uptime
- Eventos de kernel para anomalias de performance

### 2. Camada de Cognição (Cérebro Local)
- Engine: Ollama (SLM local)
- Raciocínio contextual: "O aumento de CPU é o backup ou uma anomalia?"
- Memória de sessão: mantém estado entre leituras

### 3. Camada de Atuação (Músculos)
- Hardening dinâmico via cgroups
- Auto-healing via systemd
- Sempre com confirmação humana antes de ações destrutivas

### Interface: Terminal
O agente fala pelo terminal — a interface nativa do sistema operacional.

```
$ sentinel watch

[14:23:01] Sentinel iniciado. Observando...
[14:23:05] Load: 0.8 0.9 0.75 — normal.
[14:23:10] Load: 0.9 0.8 0.80 — normal.
[14:30:15] Load: 3.2 2.1 1.40 — ATENÇÃO.
           ┌─ CPU spikou 320% em 5s
           ├─ Top process: chrome (pid 1234) 45% CPU
           ├─ Contexto: não é janela de backup
           └─ Ação recomendada: investigar chrome

[15:00:00] MemFree: 512MB (3% do total) — CRÍTICO.
           ┌─ OOM pode ser acionado em ~2min
           └─ Top consumer: java (pid 5678) 4.2GB

Pressione 'a' para agir, 'i' para ignorar, 'd' para detalhes, 'q' para sair.
```
Ver detalhes: `sentinel watch --help`

---

## Stack Tecnológica

| Camada | Tecnologia | Uso |
|---|---|---|
| **Linguagem** | Python 3.x | Prototipagem rápida |
| **IA Local** | Ollama (SLM) | Inferência local, offline-first |
| **Interface** | stdout / Rich | Terminal nativo, TUI opcional |
| **Ambiente** | alpine | unix |
| **Container** | Docker (M0.2+) | Deployment |

Removido da stack: Evolution API, WhatsApp, Zabbix. O agente é parte do kernel — fala pelo terminal.

---

## Roadmap: Os 4 Milestones

Cada milestone prova uma afirmação da tese.

| Milestone | Afirmação | Quando |
|---|---|---|
| **M0: Detecção** | O agente consegue ver o kernel com fidelidade | Maio 2026 |
| **M1: Diferenciação** | O agente distingue padrão normal de anomalia | Junho 2026 |
| **M2: Ação** | O agente atua sobre o kernel com segurança | Julho 2026 |
| **M3: Identidade** | O agente mantém contexto e sabe que é parte do kernel | Agosto 2026 |

Ver detalhes: [[milestones.md]]

---

## M0 — O Observador (Plano Imediato)

**Afirmação da tese:** "O agente consegue ver o kernel com fidelidade."

**Entregável:** `sentinel_0.py` — 50 linhas, zero dependências externas.

- `read_loadavg()` → `/proc/loadavg`
- `read_meminfo()` → `/proc/meminfo`
- `read_stat()` → `/proc/stat`
- `read_uptime()` → `/proc/uptime`
- `main()` → snapshot dict no terminal

**O que NÃO está no M0:** Ollama, Docker, JSON log, TUI. Só `/proc` funcionando. Commit. Done.

---

## O Comando

```bash
sentinel watch               # Observa e reporta no terminal
sentinel watch --interactive # Sugere ações e pede confirmação
sentinel watch --quiet       # Só alerta quando crítico
sentinel watch --help        # Modos e opções
```

---

## Conexão com Leitura

| Milestone | Leitura | Foco |
|---|---|---|
| M0 | `man proc`, TLPI Cap 1-2 | File I/O, /proc |
| M1 | TLPI Cap 11-13 | Signals, thresholds |
| M2 | TLPI Cap 13, `man cgroups` | cgroups, systemd |
| M3 | SLM papers, prompt engineering | Contexto, estado, identidade |

---

## Status Atual

| Campo | Valor |
|---|---|
| **Milestone atual** | M0 — O Observador |
| **Progresso** | 0% (planejamento concluído) |
| **Próximo** | Implementar `sentinel_0.py` após Drill Conceito 8 |
| **Bloqueios** | Nenhum |

---

## Documentos

- [[README.md]] — Visão geral
- [[milestones.md]] — Detalhamento dos milestones
- [[progress/]] — Progresso semanal

---

## Perguntas Abertas

1. O que significa o SLM "saber que é o kernel"? Prompt engineering, fine-tuning, ou arquitetura?
2. Qual o limite de autonomia? O agente pode matar processos ou reiniciar o sistema?
3. Como auditar decisões probabilísticas? O post-mortem de uma ação ruim é viável?
4. Isso é um paper de sistemas ou de IA? A resposta define onde publicar.

---

*Este projeto é a posição intelectual de Gustavo Câmara para a era de kernels híbridos (2026-2030).*
