# Sentinel: A Hybrid Deterministic-Probabilistic Kernel Architecture

**The kernel is blind to context. The agent closes that loop.**

Sentinel is the **cognitive layer of a hybrid operating system**. It is not a monitoring daemon running on top of the OS — it is a probabilistic inference engine integrated into the kernel's anatomy, reading its state and shaping its behavior.

```
┌─────────────────────────────────────────────────────────┐
│                   HYBRID OS (HOS)                        │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────────────┐   ┌──────────────────────────┐│
│  │  KERNEL DETERMINISTIC│   │  AGENT PROBABILISTIC      ││
│  │  (Linux)              │   │  (Sentinel + SLM)        ││
│  │                       │   │                          ││
│  │  - Syscalls           │◄──│  - Reads /proc, sysfs    ││
│  │  - Scheduler          │   │  - eBPF kprobes/trace    ││
│  │  - Memory mgmt        │──►│  - Infers context        ││
│  │  - cgroups            │   │  - Decides actions       ││
│  │                       │   │  - Acts via cgroups,     ││
│  │  Rules. Guarantees.   │   │    eBPF runtime, signals  ││
│  │  Correctness.         │   │                          ││
│  │                       │   │  Heuristics. Adaptation.  ││
│  │                       │   │  Judgment.               ││
│  └──────────────────────┘   └──────────────────────────┘│
│                                                          │
│  "The kernel guarantees the system is correct.           │
│   The agent decides what to do when it is not."          │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## Core Concepts

### `io_uring` for Language

Unix made text the universal protocol. Sentinel explores whether **Natural Language is the next primitive**.

Just as `io_uring` revolutionized async I/O with low-overhead submission/completion queues, SLM inference can follow a similar contract:

1. **Process** enqueues a semantic request to the kernel.
2. **Kernel** orchestrates the request via a dedicated language subsystem.
3. **Result** returns asynchronously via callback/completion queue.

The research question: can Language Models transition from **applications on top of the OS** to **primitives within the OS**?

### The Determinism Paradox

This is the real research problem:

| Side | Nature |
|---|---|
| **Kernel / OS** | Purely deterministic and predictable |
| **SLM / Language** | Probabilistic and non-deterministic |

**Question:** How to guarantee safe and predictable behavior in a system where the core primitives are non-deterministic?

This paradox is what distinguishes Sentinel from a simple "AI monitoring script." It is not about alerting when CPU spikes — it is about **how an operating system incorporates a probabilistic layer without losing its deterministic guarantees**.

### Agent as Kernel Primitive

The agent is not an external process that observes the system. It is part of the operating system's anatomy — the body observing itself. The question is not "is the agent running?" but **"does the agent survive a kernel reboot?"**

### Self-Perception

From the BT-7274 experiment: "Agent identifying 'self' and 'others'." Self-modeling emerges from communication between local observers about persistent patterns in the computational substrate. When you force a system to model itself as an auxiliary task, it learns qualitatively different representations.

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   SENTINEL AGENT                         │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐    ┌──────────────┐                  │
│  │   SENSORS    │───▶│  COGNITION   │                  │
│  │  /proc       │    │  (Ollama)    │                  │
│  │  sysfs       │    │  SLM local   │                  │
│  │  eBPF probes │    └──────┬───────┘                  │
│  └──────────────┘           │                           │
│                             ▼                           │
│                      ┌──────────────┐                  │
│                      │  ACTUATORS   │                  │
│                      │  cgroups     │                  │
│                      │  eBPF runtime│                  │
│                      │  signals     │                  │
│                      └──────────────┘                  │
│                                                          │
│  Interface: Terminal (stdout / native)                   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### 1. Sensors (Nervous System)

- `/proc` and `sysfs` — kernel telemetry (CPU, memory, processes, uptime)
- **eBPF kprobes and tracepoints** — high-resolution kernel event streams (syscall patterns, scheduler events, memory pressure)
- Zero third-party abstractions — direct kernel interfaces only

### 2. Cognition (Local Brain)

- **Engine:** Ollama (SLM running locally)
- Domain-specific prompts: "Given this snapshot, is this normal or anomalous?"
- Contextual reasoning: "Is the CPU spike a backup or a fork bomb?"
- Session memory: maintains state across readings, builds pattern models

### 3. Actuators (Muscles)

- **cgroups** — dynamic resource constraint and isolation
- **eBPF runtime adjustments** — in-kernel policy changes without restart
- **signals** — process lifecycle control
- Always with human confirmation before destructive actions

### Interface: Terminal

The agent speaks through the terminal — the native interface of the operating system.

```
$ sentinel watch

[14:23:01] Sentinel started. Watching...
[14:23:05] Load: 0.8 0.9 0.75 — normal.
[14:30:15] Load: 3.2 2.1 1.40 — ATTENTION.
           ├─ CPU spiked 320% in 5s
           ├─ Top process: chrome (pid 1234) 45% CPU
           ├─ Context: not backup window
           └─ Recommended: investigate chrome

[15:00:00] MemFree: 512MB (3%) — CRITICAL.
           ├─ OOM may trigger in ~2min
           └─ Top consumer: java (pid 5678) 4.2GB

Press 'a' to act, 'i' to ignore, 'd' for details, 'q' to quit.
```

---

## Stack

| Layer | Technology | Role |
|---|---|---|
| **Language** | Python 3.x | Rapid prototyping, orchestration |
| **AI / Inference** | Ollama (SLM) | Local inference, offline-first |
| **Kernel Probing** | eBPF (bcc / bpftrace) | High-resolution telemetry |
| **Interface** | stdout / terminal | Native OS interface |
| **Environment** | Alpine Linux | Minimal, deterministic base |
| **Container** | Docker | Reproducible deployment |

---

## Related Work

### Direct Lineage — BT-7274 Root

These papers form the conceptual DNA of the project. They address the question of what happens when a computational system models itself.

- **Zhuge et al. (2026).** *Neural Computers.* Meta AI + KAUST. [arXiv:2604.06425](https://arxiv.org/pdf/2604.06425) — The closest architectural intuition: neural computation as system primitive.
- **Fitz (2025).** *Testing the Machine Consciousness Hypothesis.* Caltech. [arXiv:2512.01081](https://arxiv.org/pdf/2512.01081) — Defines consciousness as a "substrate-free functional property of computational systems capable of second-order perception." Self-models emerge from communication between local observers about persistent patterns in the computational substrate.
- **Unexpected Benefits of Self-Modeling in Neural Systems (2024).** [arXiv:2407.10188](https://arxiv.org/pdf/2407.10188) — Empirical evidence: forcing a network to model itself as an auxiliary task produces qualitatively different representations. Self-modeling as a primitive, not a byproduct.

### Theoretical Foundation

These works establish the philosophical and mathematical grounding for autonomous computational systems.

- **Computational Autopoiesis: A New Architecture for Autonomous AI (2025).** — Argues that LLMs are sophisticated function approximators but not autonomous, and proposes autopoiesis as an engineering principle. Introduces "Introspective Clustering for Autonomous Correction" and "Categorical Dissipative Networks." Bridges Maturana/Varela to practical architecture.
- **Autopoiesis of the Artificial: from Systems to Cognition (2023).** ScienceDirect. — Academic review connecting autopoiesis with cognitive modeling.
- **From Intelligence to Autopoiesis (2025).** Frontiers. — Uses Luhmann (systems theory) to argue that classical Turing machines are not sense-making systems because they lack self-reference and contingent selection.

### Architectural Anchors

These works ground the vision in concrete system design patterns.

- **Kernel Based Cognitive Architecture for Autonomous Agents (2022).** — Proposes a "universal cognitive kernel" separating Umwelt layer (embodiment interface) from mental functions layer. Conceptually close to Sentinel's Sensors → Cognition → Actuation pipeline.
- **AEROS: Single-Agent Operating Architecture with Embodied Capability Modules (2026).** — Agent as OS, with pluggable runtime modules. Formalizes the "agent-as-OS" paradigm.
- **RoboOS (FlagOpen).** — Open source. Brain-Cerebellum hierarchical architecture. Applied but demonstrates the vocabulary being built.

---

## Origins

Sentinel is the direct evolution of **BT-7274: Agentic OS Embryo**, absorbed on 2026-05-04. BT-7274 was the first experiment — a 3-day MVP that validated the direction but revealed the scope (Alpine VM, QEMU, OpenRC) exceeded fluency at the time.

What survives from BT-7274 and is incorporated here: the original hypothesis (SLMs as kernel primitives), the determinism paradox, the io_uring semantic interface analogy, and the concept of the agent as an inseparable part of the OS rather than an external observer.

The BT-7274 experiment is archived at `bt7274/` for archaeological reference.

---

## Quick Start

```bash
sentinel watch               # Observe and report to terminal
sentinel watch --interactive # Suggest actions, ask for confirmation
sentinel watch --quiet       # Alert only when critical
sentinel watch --help        # Modes and options
```

---

## Open Questions

1. What does it mean for an SLM to "know it is the kernel"? Prompt engineering, fine-tuning, or architecture?
2. What is the limit of autonomy? Can the agent kill processes or reboot the system?
3. How to audit probabilistic decisions? Is post-mortem of a wrong action feasible?
4. Is this a systems paper or an AI paper? The answer defines where to publish.

---

## Documents

- [`sentinel_agent_vision.md`](sentinel_agent_vision.md) — Full vision, roadmap, and detailed thesis
- [`bt7274/`](bt7274/) — Archaeological reference: the precursor experiment

---

*This project is the intellectual position of Gustavo Camara for the era of hybrid kernels (2026-2030).*
