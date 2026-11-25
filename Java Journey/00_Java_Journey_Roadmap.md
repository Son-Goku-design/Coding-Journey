# 🗺️ Java Journey — Complete Learning Roadmap (*der Lernfahrplan*)

Welcome to your structured, step-by-step **Java Programming Curriculum (*der Java-Lehrplan*)** from complete beginner to advanced level.

## 📜 Course Rules (*die Kursregeln*)
1. **German Terminology (*deutsche Fachbegriffe*)**: Every Java or programming concept is introduced with its exact German technical term in parentheses (including grammatical gender: *der/die/das*).
2. **Hands-On Checkpoints (*Praxis-Meilensteine*)**: Topics are grouped into logical milestones.
3. **Coding Exercises & Mini-Projects (*Programmierübungen & Miniprojekte*)**: Every milestone ends with **2 short coding exercises** and **1 practical mini-project** combining the concepts learned so far.
4. **Interactive Pacing (*interaktives Lerntempo*)**: Work through each milestone and submit your exercises/mini-projects for review!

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
  * Multidimensional Arrays (*die mehrdimensionalen Arrays / Matrizen*)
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
  * Enumerations (`enum` — *der Aufzählungstyp*) & Modern Java Records (`record` — *die Datensatzklasse*)
  * *Extra Topic*: Functional Interfaces (`@FunctionalInterface` — *die Funktionalen Schnittstellen*) & Lambda Expressions (*die Lambda-Ausdrücke* `->`)

---

## 🟣 Phase 3: Intermediate (*die Mittelstufe*)

* **Milestone 10: Exception Handling (*die Ausnahmebehandlung*)** *(Locked 🔒)*
  * Exceptions (*die Ausnahmen*) vs. Errors (*die Laufzeitfehler*), Call Stack (*der Aufrufstapel*)
  * Checked Exceptions (*geprüfte Ausnahmen*) vs. Unchecked / Runtime Exceptions (*ungeprüfte Laufzeitausnahmen*)
  * `try`, `catch`, `finally` Blocks & `try-with-resources` (*automatische Ressourcenverwaltung*)
  * Throwing Exceptions (`throw`, `throws`) & Custom Exception Classes (*eigene Ausnahmeklassen*)

* **Milestone 11: Generics (*die Generischen Typen*) & Collections Framework (*das Sammlungs-Framework*)** *(Locked 🔒)*
  * Wrapper Classes (*die Wrapper-Klassen / Hüllklassen*) & Autoboxing / Unboxing
  * Generics (*die Generischen Typen*) & Type Parameters (*die Typparameter* `<T>`)
  * Lists (*die Listen*): `ArrayList` vs. `LinkedList`
  * Sets (*die Mengen*): `HashSet`, `TreeSet`
  * Maps (*die Zuordnungen / Schlüssel-Wert-Paare*): `HashMap`, `TreeMap`
  * Iterators (*die Iteratoren*), `Comparable` & `Comparator` (*Vergleichsschnittstellen*)

* **Milestone 12: File I/O (*die Dateiein- und -ausgabe*) & Modern Date/Time API (*die Datum-und-Zeit-API*)** *(Locked 🔒)*
  * Paths & Files (`java.nio.file.Path`, `Files` — *das Dateisystem*)
  * Reading & Writing Text Files (*Textdateien lesen und schreiben*): `BufferedReader`, `BufferedWriter`
  * Modern Date & Time API (`LocalDate`, `LocalTime`, `LocalDateTime`, `Duration`)

* **Milestone 13: Build Tools (*die Build-Werkzeuge*) & Unit Testing (*der Komponententest / Modultest*) with JUnit 5** *(Locked 🔒)*
  * Maven Project Structure (*die Maven-Projektstruktur*) & Dependencies (*die Abhängigkeiten*)
  * Unit Testing (*das Modultesten*), Test Annotations (`@Test`, `@BeforeEach`, `@ParameterizedTest`)
  * Assertions (*die Zusicherungen / Überprüfungen*): `assertEquals`, `assertTrue`, `assertThrows`
  * Test-Driven Development — TDD (*die Testgetriebene Entwicklung*)

---

## 🔴 Phase 4: Advanced (*die Fortgeschrittenen- / Expertenstufe*)

* **Milestone 14: Functional Programming (*die Funktionale Programmierung*), Lambdas (*die Lambda-Ausdrücke*) & Streams API (*die Datenstrom-API*)** *(Locked 🔒)*
  * Functional Interfaces (*die Funktionalen Schnittstellen*): `Predicate`, `Function`, `Consumer`, `Supplier`
  * Lambda Expressions (*die Lambda-Ausdrücke* `->`) & Method References (*die Methodenreferenzen* `::`)
  * Stream Pipeline (*die Stream-Verarbeitungspipeline*): `filter`, `map`, `sorted`, `collect`, `reduce`
  * `Optional<T>` (*der Optional-Container zur Vermeidung von `NullPointerException`*)

* **Milestone 15: Multithreading (*die Nebenläufigkeit / Multithreading*) & Concurrency (*die Gleichzeitigkeit*)** *(Locked 🔒)*
  * Threads (*die Ausführungsstränge / Threads*), `Runnable`, Thread Lifecycle (*der Thread-Lebenszyklus*)
  * Race Conditions (*die Wettlaufsituationen*), Synchronization (*die Synchronisation*), Deadlocks (*die Verklemmungen*)
  * ExecutorService (*der Thread-Pool*), `CompletableFuture` (*asynchrone Programmierung*) & Java 21 Virtual Threads (*virtuelle Threads*)

* **Milestone 16: Software Architecture (*die Softwarearchitektur*), SOLID Principles (*die SOLID-Prinzipien*), Design Patterns (*die Entwurfsmuster*) & Final Capstone Project (*das Abschlussprojekt*)** *(Locked 🔒)*
  * Clean Code & SOLID Principles (*die SOLID-Prinzipien*)
  * Classic Design Patterns (*die Entwurfsmuster*): Singleton, Factory, Strategy, Observer, Builder
  * Full End-to-End Capstone Application (*das umfassende Abschlussprojekt*)
