# Milestones — Sentinel Agent

> Cada milestone prova uma afirmação da tese dos kernels híbridos.

---

## M0: Detecção — "O agente consegue ver o kernel com fidelidade"

**Duração:** 2-3h | **Prazo:** Maio 2026

**Entregável:** `sentinel_0.py` — 50 linhas, zero dependências externas.

### Checklist

- [ ] `read_loadavg()` — lê `/proc/loadavg`, retorna dict com 1min, 5min, 15min
- [ ] `read_meminfo()` — lê `/proc/meminfo`, retorna dict com MemTotal, MemFree, MemAvailable, Buffers, Cached
- [ ] `read_stat()` — lê `/proc/stat`, retorna dict com user, nice, system, idle, iowait
- [ ] `read_uptime()` — lê `/proc/uptime`, retorna uptime e idle como floats
- [ ] `main()` — coleta todas as métricas, imprime snapshot formatado no terminal

### O que NÃO está no M0

- Ollama / SLM
- Docker / container
- JSON log estruturado
- TUI / cores / rich
- Modo interativo

### Exemplo de output

```
$ python sentinel_0.py

=== Sentinel M0 — Snapshot do Sistema ===

CPU:
  user:    123456
  system:  234567
  idle:    8901234 (95.3%)
  iowait:  5678

Load Average:
  1min:  0.80
  5min:  0.90
  15min: 0.75

Memória:
  Total:      16384000 KB (15.6 GB)
  Free:        8192000 KB (7.8 GB)
  Available:  10240000 KB (9.8 GB)

Uptime: 123456.78s (1d 10h 17m)
```

### Dependência de Drill

Só iniciar após completar Conceito 8 (File I/O) do Drill. Os exercícios `c8_2`, `c8_3`, `c8_4` são literalmente os sensores do M0.

---

## M1: Diferenciação — "O agente distingue padrão normal de anomalia"

**Duração:** 8-12h | **Prazo:** Junho 2026

**Entregável:** `sentinel_1.py` — adiciona thresholds + Ollama reasoning.

### Checklist

- [ ] Thresholds por métrica (CPU > 3.0, mem < 10%, load > 2.0)
- [ ] Detecção de rajada: N leituras consecutivas acima do threshold
- [ ] Integração Ollama: "Dado este snapshot, isso é normal ou anômalo?"
- [ ] Output colorido por severidade (verde/amarelo/vermelho)
- [ ] Modo `sentinel watch` funcional — loop de leitura com intervalo configurável

### Exemplo de output

```
$ sentinel watch --interval 5

[14:23:01] Sentinel iniciado. Observando a cada 5s...
[14:23:05] Load: 0.8 0.9 0.75 — normal.
[14:23:10] Load: 0.9 0.8 0.80 — normal.
[14:30:15] Load: 3.2 2.1 1.40 — ATENÇÃO.
           ┌─ CPU spikou 320% em 5s
           ├─ Top process: chrome (pid 1234) 45% CPU
           ├─ Ollama: "Anômalo. Chrome consumindo recurso atípico."
           └─ Ação recomendada: investigar chrome
```

---

## M2: Ação — "O agente atua sobre o kernel com segurança"

**Duração:** 12-16h | **Prazo:** Julho 2026

**Entregável:** `sentinel_2.py` — adiciona atuadores + modo interativo.

### Checklist

- [ ] Ações seguras: log de evento, alerta no terminal
- [ ] Ações com confirmação: ajuste de cgroups, restart de serviço
- [ ] Guardrails: blocklist de comandos perigosos, limites de recurso
- [ ] Modo `--interactive`: o agente pergunta antes de agir
- [ ] Rollback: se ação piorar a métrica, reverte

### Exemplo de output interativo

```
[15:00:00] MemFree: 512MB (3%) — CRÍTICO.
           ┌─ OOM pode ser acionado em ~2min
           ├─ Top consumer: java (pid 5678) 4.2GB
           └─ Ação disponível: limitar java a 2GB via cgroups

> O que fazer? [a] Aplicar limite  [i] Ignorar  [s] Sugerir outra  [q] Sair
> a
[15:00:03] cgroups: java (5678) limitado a 2GB. MemFree recuperou para 1.2GB.
```

---

## M3: Identidade — "O agente mantém contexto e sabe que é parte do kernel"

**Duração:** 16-20h | **Prazo:** Agosto 2026

**Entregável:** `sentinel_3.py` — estado persistente, memória de sessão, TUI.

### Checklist

- [ ] Estado persistente: histórico de decisões e seus resultados
- [ ] Prompt contextual do SLM: "You are the cognitive layer of this operating system. Your decisions shape the kernel's behavior..."
- [ ] Aprendizado de padrões: "Ontem às 3am a CPU spikou — era o backup. Hoje é igual."
- [ ] TUI leve com Rich: dashboard de saúde, histórico, recomendações
- [ ] Auditoria: log de todas as decisões para post-mortem

---

## Perguntas Abertas (para resolver antes do M3)

1. O que significa o SLM "saber que é o kernel"? Prompt engineering, fine-tuning, ou arquitetura?
2. Qual o limite de autonomia? O agente pode matar processos? Reiniciar o sistema?
3. Como auditar decisões probabilísticas? O post-mortem de uma ação ruim é viável?
4. Isso é um paper de sistemas ou de IA? A resposta define onde publicar.

---

*Atualizado: 04/05/2026*
