# Coding Journey: Dual-Track Roadmap for AI/ML Engineer & Data Scientist (2026+ Ready)

This repository tracks two complementary programming journeys designed to prepare you for **AI/ML Engineer**, **Machine Learning Engineer**, and **Data Scientist** roles in the **current (2026+) and future job market**—combining **Python** (primary AI/DS engine) with **Java 21+** (university software engineering + enterprise JVM data & AI production).

- **Primary AI/ML & Data Science Track:** [`Python Journey/Python_Journey.md`](./Python%20Journey/Python_Journey.md) *(14 Modules + 5 Portfolio Checkpoints)*
- **Enterprise JVM, Data & Systems Track:** [`Java Journey/00_Java_Journey_Roadmap.md`](./Java%20Journey/00_Java_Journey_Roadmap.md) *(18 Milestones across 5 Phases, bilingual English + German Fachbegriffe)*
- **Python Environment Guide:** [`Python Journey/uv_Setup_and_Starter_Guide.md`](./Python%20Journey/uv_Setup_and_Starter_Guide.md)

---

## 1. Python Journey vs. Java Journey — Side-by-Side Comparison

| Dimension | Python Journey | Java Journey |
| :--- | :--- | :--- |
| **Role in 2026+ AI/ML & DS Job Market** | **Mandatory Primary Language (85–95% of roles):** EDA, SQL/DuckDB analytics, statistics/A-B testing, `scikit-learn`/XGBoost, PyTorch/LoRA fine-tuning, LLM/RAG/MCP agents, Evals, FastAPI. | **High-Value Enterprise Multiplier (DACH / Enterprise Tech):** High-throughput backend services (Spring Boot + Java 21 Virtual Threads), real-time streaming (**Apache Kafka**), Big Data (**Apache Spark**), sub-ms embedded inference (**ONNX Runtime Java**), and Enterprise LLM orchestration (**Spring AI / LangChain4j + MCP**). |
| **Curriculum Scope (Updated)** | **14 Modules + 5 Checkpoints** covering Core Python, SWE (`uv`, Git, `pytest`, `ruff`, `mypy`), Scientific Python (`NumPy`, `Pandas`, `Polars`), **SQL + `DuckDB` + Stats/A-B Testing**, Classical ML + `SHAP`, PyTorch + LoRA + ONNX, Applied AI (RAG + Agents + **MCP**), Evals & MLOps. | **18 Milestones (5 Phases)** preserving bilingual German university OOP terminology (*deutsche Fachbegriffe*), upgraded with Big-O/Queues, Jackson JSON/JSONL, `HttpClient`, **SQL/JDBC**, Mockito/Logging, Streams analytics, **Java 21 Virtual Threads**, Spring Boot + Docker, **Kafka/Spark**, **ONNX Serving**, and **Spring AI / LangChain4j + MCP**. |
| **Tooling & Standards** | `uv`, `pyproject.toml`, `pytest`, `ruff`, `mypy`/`pyright`, Docker, GitHub Actions. | Maven (`pom.xml`), Java 21 LTS, JUnit 5, Mockito, SLF4J/Logback, Spring Boot, Docker. |
| **Pedagogy Style** | Deep conceptual dry-runs, AI/ML analogies from Module 01, difficulty-graded tasks (Easy / Medium / Logic Challenge / AI/ML Bonus). | Bilingual English + German technical glossary (*der/die/das*), UML Mermaid class diagrams, 2 exercises + 1 mini-project per milestone. |
| **Recommended Effort Split** | **~75–80%** of self-study time (core hiring bar for DS & AI/ML roles). | **~20–25%** of self-study time (keep pace with HNU/university OOP + focus advanced effort on Milestones 10–18 enterprise systems). |

---

## 2. How Both Journeys Map to 2026+ Career Roles

The modern market has converged on **production-grade systems** (notebook-only profiles are no longer enough) across three overlapping specializations:

| Career Track | Non-Negotiable Core Skills (2026 & Future) | Covered In |
| :--- | :--- | :--- |
| **Data Scientist** | Advanced **SQL** (CTEs, Window Functions), **Polars** & **DuckDB**, Probability & **A/B Testing / Causal Inference**, Classical ML (`XGBoost`/`LightGBM`), Time-Series validation, **`SHAP` Explainability**, Business Storytelling, Baseline API deployment. | Python Modules **01–11**, **14** (Capstone Track C) + Java Milestone **12** (SQL/JDBC) |
| **Machine Learning Engineer (MLE)** | SWE Rigor (Git, `pytest`, `ruff`, typing, OOP), `NumPy`/`Polars`/SQL, Leak-free ML, **PyTorch**, **PEFT/LoRA & Quantization**, **ONNX / `vLLM` Inference Optimization**, Docker, CI/CD, Drift Monitoring, Distributed Pipelines (Spark/Kafka). | Python Modules **01–12**, **14** (Capstone Track B) + Java Milestones **11, 15, 17, 18 (ONNX)** |
| **Applied AI / Agent Engineer** | Async Python (`asyncio`/`httpx`), **Pydantic v2** Structured Outputs, Embeddings & **Hybrid RAG** (`pgvector`/Qdrant + reranking), **Tool Calling & MCP**, **Stateful/Graph Agents**, **Offline Evals & Online Tracing** (`Langfuse`/`MLflow`/OTel), FastAPI/Spring AI + Guardrails + **EU AI Act** governance. | Python Modules **01–08**, **13–14** (Capstone Track A) + Java Milestones **15, 16, 18 (Spring AI / MCP)** |

---

## 3. Avoid Duplicating Work: 1-to-1 Python ↔ Java Concept Map

Since you are learning both languages, **do not repeat basic logic drills unnecessarily**—transfer your mental models directly across both languages:

| Concept | Python Equivalent | Java 21 Equivalent |
| :--- | :--- | :--- |
| Immutable Data Carrier / Schema | `@dataclass(frozen=True)` / `Pydantic BaseModel` | `record` (with Compact Constructor) |
| Interface / Contract | `typing.Protocol` / `abc.ABC` | `interface` / `abstract class` |
| Anonymous Functions | `lambda x: ...` | `@FunctionalInterface` + `x -> ...` |
| Hash Map / Set ($O(1)$) | `dict`, `set` | `HashMap<K, V>`, `HashSet<T>` |
| Stack (LIFO) & Queue (FIFO) | `list` / `collections.deque` | `ArrayDeque<T>` |
| Functional Data Pipelines | Comprehensions, `Polars`, `itertools` | Java Streams (`filter`, `map`, `groupingBy`) |
| High-Concurrency I/O (LLM APIs) | `asyncio` + `httpx` | Java 21 **Virtual Threads** + `HttpClient` |
| Automated Testing & Mocking | `pytest` + `unittest.mock` | JUnit 5 + Mockito |
| Dependency & Build Management | `uv` (`pyproject.toml` + `uv.lock`) | Maven (`pom.xml`) |
| Production Model Bridge | Export via `torch.onnx.export` / `skl2onnx` | Serve via **ONNX Runtime Java** |

---

## 4. Repository Structure

```text
Coding Journey/
├── README.md                              # Unified strategy & Python vs. Java comparison
├── .gitignore                             # Ignores target/, .venv/, .env secrets, caches & heavy ML binaries
├── Python Journey/
│   ├── Python_Journey.md                  # Upgraded 14-Module AI/ML Engineer & Data Scientist Roadmap
│   ├── uv_Setup_and_Starter_Guide.md      # uv + AI/DS stack setup guide
│   ├── Module 1 - Foundations/            # Module 01 guide + assignments
│   ├── Module 2 - Control Flow/           # Module 02 guide + assignments
│   ├── Module 3 - Functions/              # Module 03 guide + assignments
│   └── Module 4 - Core Data Structures/   # Module 04 guide + assignments
└── Java Journey/
    ├── 00_Java_Journey_Roadmap.md         # Upgraded 18-Milestone Roadmap (with Enterprise Data & AI Phase 5)
    ├── pom.xml                            # Maven configuration (Java 21 + JUnit 5)
    └── src/main/java/
        ├── milestone01/ ... milestone09/  # Written guides & exercises
        └── Milestone09Project/            # (Note: rename package to lowercase, e.g. milestone09.project)
```

---

## 5. Immediate Next Steps

1. **Fix minor bugs in completed practice files** (listed in your review checklist: e.g., Python `Module 2/Easy1.py` negative-age handling, `Module 2/Medium3.py` missing `break`, `Module 1/BMI.py` `ft` vs `m`, Java `InvoiceCalculator.java` stray `scanner.next()`, Java `DiscountPolicyDemo.java` variable typo).
2. **Finish Python Module 04 assignments & Milestone Project 1** before moving into **Module 05 (File I/O, JSONL, `uv`, Git & CLI)**.
3. **Stay disciplined on Git:** Commit your moved Python assignment folders, remove any stray files (like `Java Journey/skills/`), and never commit `target/`, `.env`, or raw datasets.
