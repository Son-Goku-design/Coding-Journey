# 🗺️ Java Journey — Complete Learning Roadmap (*der Lernfahrplan*)
### From Java Foundations to Enterprise Data, Production Microservices & Applied AI (*Von den Grundlagen bis zu Enterprise-Datenpipelines & KI auf der JVM*)

Welcome to your structured, step-by-step **Java Programming Curriculum (*der Java-Lehrplan*)** — aligned both with **German university computer science / software engineering standards** (*deutsche Fachbegriffe*) **and** with where **Java 21+ actually wins in the 2026+ AI/ML Engineer & Data Scientist job market**.

> **How Java Complements Your Python AI/ML & Data Science Journey:**
> * **Python** ([`Python_Journey.md`](../Python%20Journey/Python_Journey.md)) is your **primary track (~75–80% focus)** for Data Science, Statistics, SQL/DuckDB, `scikit-learn`, PyTorch, and rapid AI prototyping.
> * **Java 21+ (JVM)** is your **strategic enterprise & systems multiplier (~20–25% focus)**: while Python trains models, **Java powers enterprise production** across Europe/DACH and global tech — high-throughput microservices (**Spring Boot** + **Virtual Threads**), real-time streaming (**Apache Kafka**), distributed big data (**Apache Spark**), embedded low-latency model serving (**ONNX Runtime Java**), and enterprise LLM orchestration (**Spring AI / LangChain4j + MCP**).
> * See the root [`README.md`](../README.md) for the full side-by-side comparison and 1-to-1 concept map between Python and Java.

---

## 📜 Course Rules (*die Kursregeln*)
1. **German Terminology (*deutsche Fachbegriffe*)**: Every Java, Data, or AI systems concept is introduced with its exact German technical term in parentheses (including grammatical gender: *der/die/das*).
2. **Hands-On Checkpoints (*Praxis-Meilensteine*)**: Topics are grouped into logical milestones with Maven (`pom.xml`, Java 21) and JUnit 5.
3. **Coding Exercises & Mini-Projects (*Programmierübungen & Miniprojekte*)**: Every milestone ends with **2 short coding exercises** and **1 practical mini-project** combining the concepts learned so far.
4. **No Redundant Busywork (*Kein doppelter Leerlauf*)**: Once you master a core logic pattern in Python (loops, conditionals, recursion), focus in Java on **static typing (*statische Typisierung*), OOP architecture (*OOP-Architektur*), JVM concurrency (*Nebenläufigkeit*), and enterprise AI/data patterns**.

---

## 🟢 Phase 1: Basics (*die Grundlagen*)

* **[Milestone 1: Program Structure, Variables, Data Types, Operators & Console I/O](src/main/java/milestone01/Milestone_01_Variables_DataTypes_Operators.md)**
  * Java Source Code (*der Quellcode*), Compiler (*der Compiler / Übersetzer*), Bytecode (*der Bytecode*), JVM (*die Java Virtuelle Maschine*)
  * Class (*die Klasse*), Main Method (*die Hauptmethode*), Statement (*die Anweisung*), Block (*der Anweisungsblock*)
  * Variable (*die Variable*), Constant (*die Konstante*), Declaration (*die Deklaration*), Initialization (*die Initialisierung*)
  * Primitive Data Types (*die Primitiven Datentypen*): `int`, `long`, `double`, `float`, `boolean`, `char`, `byte`, `short`
  * Reference Data Type (*der Referenzdatentyp*): `String` (*die Zeichenkette*)
  * Arithmetic Operators (*die Arithmetischen Operatoren*), Integer Division (*die Ganzzahldivision*), Modulo (*der Modulo-Operator*)
  * Type Casting (*die Typumwandlung*): Implicit (*implizit*) & Explicit (*explizit*)
  * Console Output (*die Konsolenausgabe*) & Console Input (*die Konsoleneingabe*) with `Scanner`

* **[Milestone 2: Control Flow (*der Kontrollfluss*) — Conditional Statements (*die Bedingten Anweisungen*) & Boolean Logic (*die Boolesche Logik*)](src/main/java/milestone02/Milestone_02_Control_Flow_and_Boolean_Logic.md)**
  * Comparison Operators (*die Vergleichsoperatoren*): `==`, `!=`, `<`, `>`, `<=`, `>=`
  * Logical Operators (*die Logischen Operatoren*): `&&` (AND / *UND*), `||` (OR / *ODER*), `!` (NOT / *NICHT*), `^` (XOR)
  * Short-Circuit Evaluation (*die Kurzschlussauswertung*) & De Morgan's Laws (*die De-Morganschen Gesetze*)
  * Conditional Statements (*die Bedingten Anweisungen*): `if`, `else if`, `else`
  * Ternary Operator (*der Ternäre Operator*) `?:` & `switch` Statement / Expression (*die Switch-Anweisung / der Switch-Ausdruck*)

* **[Milestone 3: Loops (*die Schleifen*) & Iteration (*die Iteration*)](src/main/java/milestone03/Milestone_03_Loops_and_Iteration.md)**
  * `while` Loop (*die kopfgesteuerte While-Schleife*)
  * `do-while` Loop (*die fußgesteuerte Do-While-Schleife*)
  * `for` Loop (*die Zählschleife / For-Schleife*)
  * Nested Loops (*die Verschachtelten Schleifen*)
  * Loop Control Statements (*die Schleifensteuerungsanweisungen*): `break` (*der Abbruch*) & `continue` (*das Überspringen*)

* **[Milestone 4: Arrays (*die Felder / das Array*) & Strings (*die Zeichenketten*)](src/main/java/milestone04/Milestone_04_Arrays_and_Strings.md)**
  * One-Dimensional Array (*das eindimensionale Array / Feld*), Index (*der Index*), Length (*die Länge*)
  * Enhanced `for-each` Loop (*die erweiterte For-Each-Schleife*)
  * Multidimensional Arrays (*die mehrdimensionalen Arrays / Matrizen*) *(foundation for numeric matrices & feature buffers)*
  * `String` Immutability (*die Unveränderlichkeit von Zeichenketten*) & Essential String Methods (*die String-Methoden*)

* **[Milestone 5: Methods (*die Methoden*), Scope (*der Gültigkeitsbereich*) & Overloading (*die Methodenüberladung*)](src/main/java/milestone05/Milestone_05_Methods_Scope_and_Overloading.md)**
  * Method Signature (*die Methodensignatur*), Parameters (*die Parameter*) vs. Arguments (*die Argumente*)
  * Return Type (*der Rückgabetyp*), `void` (*ohne Rückgabewert*), `return` Statement (*die Rückgabeanweisung*)
  * Call by Value (*die Wertübergabe*), Variable Scope (*der Gültigkeitsbereich von Variablen*)
  * Method Overloading (*die Methodenüberladung*) & Recursion (*die Rekursion*)

---

## 🔵 Phase 2: Object-Oriented Programming (*die Objektorientierte Programmierung — OOP*)

* **[Milestone 6: Classes (*die Klassen*), Objects (*die Objekte*), Attributes (*die Attribute*) & Constructors (*die Konstruktoren*)](src/main/java/milestone06/Milestone_06_Classes_Objects_and_Constructors.md)**
  * Class as Blueprint (*die Klasse als Bauplan*) vs. Object / Instance (*das Objekt / die Instanz*)
  * Attributes / Fields (*die Attribute / Datenfelder*) & Instance Methods (*die Instanzmethoden*)
  * Constructors (*die Konstruktoren*), Default Constructor (*der Standardkonstruktor*), Constructor Overloading (*die Konstruktorüberladung*)
  * The `this` Reference (*die `this`-Referenz*) & `null` Reference (*die Nullreferenz*)

* **[Milestone 7: Encapsulation (*die Kapselung*), Access Modifiers (*die Zugriffsmodifikatoren*) & `static` Members (*statische Elemente*)](src/main/java/milestone07/Milestone_07_Encapsulation_AccessModifiers_and_Static.md)**
  * Information Hiding (*das Geheimnisprinzip*) & Encapsulation (*die Datenkapselung*)
  * Access Modifiers (*die Zugriffsmodifikatoren*): `private`, `default` (package-private), `protected`, `public`
  * Getters (*die Getter-Methoden / Zugriffsmethoden*) & Setters (*die Setter-Methoden / Änderungsmethoden*)
  * Class Variables & Class Methods (*die Klassenvariablen und Klassenmethoden*) with `static` (*das Schlüsselwort `static`*)

* **[Milestone 8: Inheritance (*die Vererbung*) & Polymorphism (*die Polymorphie / Vielgestaltigkeit*)](src/main/java/milestone08/Milestone_08_Inheritance_and_Polymorphism.md)**
  * Superclass / Base Class (*die Oberklasse / Basisklasse*) & Subclass / Derived Class (*die Unterklasse / abgeleitete Klasse*) with `extends`
  * The `super` Keyword (*das Schlüsselwort `super`*) & Super Constructor Calls (*Konstruktoraufruf der Oberklasse*)
  * Method Overriding (*das Überschreiben von Methoden*) & `@Override` Annotation (*die Annotation*)
  * Dynamic Binding (*die Dynamische Bindung*), Polymorphism (*die Polymorphie*), Upcasting & Downcasting, `instanceof` Operator (*der Typprüfungsoperator*)
  * The `Object` Cosmic Superclass (`toString()`, `equals()`, `hashCode()`)

* **[Milestone 9: Abstraction (*die Abstraktion*), Interfaces (*die Schnittstellen*), Enums (*die Aufzählungstypen*) & Records (*die Datensatzklassen*)](src/main/java/milestone09/Milestone_09_Abstraction_Interfaces_Enums_and_Records.md)**
  * Abstract Classes (*die Abstrakten Klassen*) & Abstract Methods (*die Abstrakten Methoden*)
  * Interfaces (*die Schnittstellen*) with `implements`, Default Methods & Multiple Interface Implementation
  * Enumerations (`enum` — *der Aufzählungstyp*) & Modern Java Records (`record` — *die Datensatzklasse*) *(later used for immutable DTOs & Structured LLM Outputs!)*
  * *Extra Topic*: Functional Interfaces (`@FunctionalInterface` — *die Funktionalen Schnittstellen*) & Lambda Expressions (*die Lambda-Ausdrücke* `->`)

---

## 🟣 Phase 3: Intermediate Engineering & Data Foundations (*Mittelstufe: Datenstrukturen, I/O, SQL & Testing*)

* **Milestone 10: Exception Handling (*die Ausnahmebehandlung*) & Defensive Data Validation (*die Eingabevalidierung*)** *(Locked 🔒)*
  * Exceptions (*die Ausnahmen*) vs. Errors (*die Laufzeitfehler*), Call Stack (*der Aufrufstapel*)
  * Checked Exceptions (*geprüfte Ausnahmen*) vs. Unchecked / Runtime Exceptions (*ungeprüfte Laufzeitausnahmen*)
  * `try`, `catch`, `finally` Blocks & `try-with-resources` (*automatische Ressourcenverwaltung*)
  * Throwing Exceptions (`throw`, `throws`) & Custom Exception Classes (*eigene Ausnahmeklassen*) for resilient data pipelines

* **Milestone 11: Generics (*die Generischen Typen*), Collections Framework (*das Sammlungs-Framework*) & Big-O Complexity (*die Zeitkomplexität*)** *(Locked 🔒)*
  * Wrapper Classes (*die Wrapper-Klassen / Hüllklassen*) & Autoboxing / Unboxing
  * Generics (*die Generischen Typen*) & Type Parameters (*die Typparameter* `<T>`)
  * Lists (*die Listen*): `ArrayList` vs. `LinkedList`, Immutable Collections (`List.of`, `Map.of`)
  * **Stacks, Queues & Heaps (*Stapel, Warteschlangen & Heaps*)**: `ArrayDeque` (LIFO/FIFO in $O(1)$) & `PriorityQueue` (Top-K retrieval / ranking!)
  * Sets (*die Mengen*): `HashSet`, `TreeSet` & Maps (*die Zuordnungen*): `HashMap`, `TreeMap`
  * **Big-O Time Complexity (*die O-Notation / Laufzeitkomplexität*)**: $O(1)$ vs. $O(\log n)$ vs. $O(n)$ trade-offs for interviews & high-scale data
  * Iterators (*die Iteratoren*), `Comparable` & `Comparator` (*Vergleichsschnittstellen*)

* **Milestone 12: File I/O (*Dateiverarbeitung*), JSON/JSONL, HTTP APIs & SQL via JDBC (*Datenbankanbindung*)** *(Locked 🔒)*
  * Paths & Streaming Files (`java.nio.file.Path`, `Files.lines` — *speicherschonendes Zeilen-Streaming*), Modern Date/Time API (`Instant`, `LocalDate`, `Duration`)
  * **Structured Data Formats (*strukturierte Datenformate*)**: Parsing CSV, **JSON & JSONL** with **Jackson** (`ObjectMapper` + Java `record`s)
  * **Calling REST & AI APIs (*REST-Schnittstellen aufrufen*)**: Java's built-in `java.net.http.HttpClient` + Environment Variables (`System.getenv`) for API keys
  * **Relational Databases & SQL (*Relationale Datenbanken*)**: **JDBC** (*Java Database Connectivity*), `PreparedStatement` (preventing SQL injection!), querying **PostgreSQL** or local **DuckDB** from Java!

* **Milestone 13: Build Tools (*Build-Werkzeuge*), Automated Testing (*Automatisiertes Testen*), Logging & Git/CI** *(Locked 🔒)*
  * Maven Project Structure (*die Maven-Projektstruktur*), `pom.xml` Dependency Management (*die Abhängigkeitsverwaltung*) & `.gitignore` discipline (`target/` never committed!)
  * Unit Testing (*der Komponententest*) with **JUnit 5**: `@Test`, `@BeforeEach`, `@ParameterizedTest`, `assertEquals`, `assertThrows`
  * **Mocking External APIs & Databases (*Mocking*)** with **Mockito** (testing services without burning LLM tokens or hitting live DBs)
  * Structured Logging (*strukturiertes Logging*) with **SLF4J / Logback** & Test-Driven Development — TDD (*die Testgetriebene Entwicklung*)

---

## 🔴 Phase 4: Modern Java 21+, High-Concurrency & Production Microservices (*Fortgeschritten: Moderne JVM & Backend-Systeme*)

* **Milestone 14: Functional Programming (*Funktionale Programmierung*), Streams API (*die Datenstrom-API*) & Java 21 Pattern Matching** *(Locked 🔒)*
  * Functional Interfaces (*die Funktionalen Schnittstellen*): `Predicate`, `Function`, `Consumer`, `Supplier`
  * Lambda Expressions (*die Lambda-Ausdrücke* `->`) & Method References (*die Methodenreferenzen* `::`)
  * **Stream Data Pipelines (*die Stream-Verarbeitungspipeline*)**: `filter`, `map`, `flatMap`, `sorted`, `reduce`, and analytical aggregations (`Collectors.groupingBy`, `summarizingDouble` — Java's DataFrame-style aggregation!) + Parallel Streams
  * `Optional<T>` (*der Optional-Container zur Vermeidung von `NullPointerException`*)
  * **Modern Java 21 Data Modeling**: `sealed` interfaces/classes (*versiegelte Typen*) + Pattern Matching `switch` (ideal for typed agent events, tool results, and API responses!)

* **Milestone 15: Concurrency (*Nebenläufigkeit*), Async Pipelines & Java 21 Virtual Threads (*Virtuelle Threads*)** *(Locked 🔒)*
  * Threads (*die Ausführungsstränge*), `Runnable`, Race Conditions (*Wettlaufsituationen*), Synchronization (*Synchronisation*), Deadlocks (*Verklemmungen*), Thread-Safe Collections (`ConcurrentHashMap`, `BlockingQueue`)
  * `ExecutorService` (*der Thread-Pool*) & `CompletableFuture` (*asynchrone Programmierung*)
  * **Java 21 Virtual Threads (*Virtuelle Threads — Project Loom*)**: Handling thousands of concurrent I/O-bound LLM API calls, vector DB lookups, and HTTP requests cleanly with `Executors.newVirtualThreadPerTaskExecutor()` (Java's high-throughput counterpart to Python's `asyncio`!)

* **Milestone 16: Clean Architecture (*Softwarearchitektur*), SOLID Principles & Production APIs with Spring Boot** *(Locked 🔒)*
  * Clean Code, SOLID Principles (*die SOLID-Prinzipien*) & Dependency Injection (*die Abhängigkeitsinjektion*)
  * Practical Design Patterns (*Entwurfsmuster*) actually used in AI/Data backends: **Strategy** (swappable models/retrievers), **Factory**, **Builder**, **Adapter**
  * **Production REST Microservices with Spring Boot**: REST Controllers, immutable DTO `record`s, Bean Validation, externalized config, **Docker** containerization, and **Micrometer / OpenTelemetry** observability (*Metriken & Tracing*)

---

## 🟣 Phase 5: Enterprise Data Engineering & Applied AI on the JVM (*Enterprise Data Engineering & Angewandte KI auf der JVM*)
*(This phase transforms your Java foundation into a rare, high-demand **Polyglot AI/ML & Data Systems** skill set!)*

* **Milestone 17: Real-Time Event Streaming (*Echtzeit-Streaming*) & Distributed Data Pipelines (*Verteilte Datenpipelines*)** *(Locked 🔒)*
  * **Apache Kafka (*Ereignis-Streaming*)**: Topics, Partitions, Producers, Consumers, Consumer Groups — streaming live enterprise events to keep ML feature stores and **RAG vector indexes** continuously up to date!
  * **Apache Spark on the JVM (*Verteilte Datenverarbeitung*)**: Understanding Spark's JVM architecture (Driver/Executors, Lazy Transformations, Parquet ETL, **Spark MLlib** intuition) so you can collaborate seamlessly with Big Data teams (and understand what happens under the hood of PySpark!)

* **Milestone 18: Enterprise AI Orchestration (*Enterprise-KI-Orchestrierung*) & Embedded ML Serving (*Modell-Bereitstellung*) — Final Capstone** *(Locked 🔒)*
  * **Python -> Java ML Bridge with ONNX Runtime (`onnxruntime`)**: Load a model trained in Python (`scikit-learn` / `PyTorch` from `Python Journey` Module 12 -> `.onnx`) and run **sub-millisecond inference directly inside Java** with zero Python runtime overhead!
  * **Enterprise LLM & Agent Engineering with Spring AI / LangChain4j**:
    * `ChatClient` / declarative AI services with **Structured Outputs mapped directly to Java `record`s**
    * Enterprise **RAG** (Document ingestion, embeddings, Vector Stores like `pgvector` / Qdrant)
    * **Tool Calling & MCP (*Model Context Protocol*)** integration inside Java microservices
    * Production guardrails, token/cost tracking via Micrometer/OpenTelemetry, and JUnit 5 evaluation tests
  * **🏆 Final Capstone (*das Brücken-Abschlussprojekt*)**: Build and Dockerize a Java 21 + Spring Boot microservice that either **(A)** serves your Python-trained `.onnx` ML model at high concurrency with Virtual Threads, OR **(B)** exposes a grounded Enterprise RAG / MCP Assistant using Spring AI / LangChain4j with full JUnit 5 tests and observability!
