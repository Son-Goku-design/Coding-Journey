# 🚀 Milestone 1: Program Structure (*die Programmstruktur*), Variables (*die Variablen*), Data Types (*die Datentypen*), Operators (*die Operatoren*) & Console I/O (*die Konsolenein- und -ausgabe*)

> **Phase 1: Basics (*die Grundlagen*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md)

---

## 🇩🇪 Milestone 1 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Source Code | *der Quellcode* |
| Compiler | *der Compiler / der Übersetzer* |
| Bytecode | *der Bytecode* |
| Java Virtual Machine (JVM) | *die Java Virtuelle Maschine* |
| Class | *die Klasse* |
| Main Method | *die Hauptmethode* |
| Entry Point | *der Einstiegspunkt* |
| Statement | *die Anweisung* |
| Semicolon | *das Semikolon* (`;`) |
| Code Block | *der Anweisungsblock* (`{ ... }`) |
| Comment | *der Kommentar* (`//` or `/* ... */`) |
| Variable | *die Variable* |
| Constant | *die Konstante* (`final`) |
| Identifier / Name | *der Bezeichner* |
| Declaration | *die Deklaration* |
| Assignment | *die Zuweisung* (`=`) |
| Initialization | *die Initialisierung* |
| Data Type | *der Datentyp* |
| Primitive Data Type | *der Primitive Datentyp* |
| Reference Data Type | *der Referenzdatentyp* |
| Integer (whole number) | *die Ganzzahl* (`int`, `long`, `short`, `byte`) |
| Floating-Point Number | *die Gleitkommazahl* (`double`, `float`) |
| Boolean (truth value) | *der Wahrheitswert* (`boolean`: `true` / `false`) |
| Single Character | *das Einzelzeichen* (`char`) |
| String (text) | *die Zeichenkette* (`String`) |
| Operator | *der Operator* |
| Expression | *der Ausdruck* |
| Integer Division | *die Ganzzahldivision* |
| Modulo / Remainder Operator | *der Modulo-Operator / Restwert-Operator* (`%`) |
| String Concatenation | *die Zeichenkettenverkettung* (`+`) |
| Increment / Decrement | *das Inkrement* (`++`) / *das Dekrement* (`--`) |
| Type Casting | *die Typumwandlung* (Implicit: *implizit*, Explicit: *explizit*) |
| Console Input / Output | *die Konsolenein- und -ausgabe* |

---

## 1. How a Java Program Works (*die Funktionsweise eines Java-Programms*)

When you write Java **Source Code (*der Quellcode*)** in a `.java` file, your computer's processor cannot run it directly. Java uses a two-step process:

1. **Compilation (*die Kompilierung*)**: The **Java Compiler (*der Compiler / Übersetzer*)** (`javac`) checks your code for **Syntax Errors (*die Syntaxfehler*)** and translates it into platform-independent **Bytecode (*der Bytecode*)** stored in a `.class` file.
2. **Execution (*die Ausführung*)**: The **Java Virtual Machine — JVM (*die Java Virtuelle Maschine*)** reads the Bytecode and executes it on your operating system (macOS, Windows, or Linux).

### Anatomy of a Java Program (*der Aufbau eines Java-Programms*)

Every runnable Java program requires at least one **Class (*die Klasse*)** whose name **must match the filename exactly** (e.g., `FirstProgram` inside `FirstProgram.java`), and a **Main Method (*die Hauptmethode*)**, which acts as the **Entry Point (*der Einstiegspunkt*)** where execution begins:

```java
package milestone01; // Package Declaration (die Paketdeklaration)

// Single-line Comment (der einzeilige Kommentar)
/*
   Multi-line Comment (der mehrzeilige Kommentar)
*/
public class FirstProgram {

    // Main Method (die Hauptmethode) - Entry Point (der Einstiegspunkt)
    public static void main(String[] args) {
        // Statement (die Anweisung) ending with a Semicolon (das Semikolon)
        System.out.println("Hallo Welt!");
    }
}
```

* **Code Block (*der Anweisungsblock*)**: Any group of code enclosed in curly braces `{ ... }`.
* **Statement (*die Anweisung*)**: A single command in Java. Every statement must end with a **Semicolon (*das Semikolon*)** `;`.

---

## 2. Variables (*die Variablen*) & Data Types (*die Datentypen*)

A **Variable (*die Variable*)** is a named storage location in **Memory (*der Arbeitsspeicher*)**. Because Java is a **Statically Typed Language (*statisch typisierte Sprache*)**, every variable must have a fixed **Data Type (*der Datentyp*)** specified when it is created.

### The 3 Steps of Working with Variables:
1. **Declaration (*die Deklaration*)**: Creating the variable by specifying its **Data Type (*der Datentyp*)** and its **Identifier (*der Bezeichner*)** (name).
2. **Assignment (*die Zuweisung*)**: Storing a value in the variable using the **Assignment Operator (*der Zuweisungsoperator*)** `=`.
3. **Initialization (*die Initialisierung*)**: Assigning a variable its very first value (often combined with declaration in a single line).

```java
int age;              // 1. Declaration (die Deklaration)
age = 25;             // 2. Assignment (die Zuweisung)

double price = 19.99; // 3. Declaration + Initialization (die Initialisierung)
price = 14.99;        // Re-assignment (die Neuzuweisung): overwriting the old value
```

> **Naming Convention (*die Namenskonvention*)**:
> * **Variables (*die Variablen*)** and **Methods (*die Methoden*)** use `camelCase` (starts with a lowercase letter, e.g., `totalScore`, `hourlyRate`).
> * **Classes (*die Klassen*)** use `PascalCase` (starts with an uppercase letter, e.g., `InvoiceCalculator`).
> * **Constants (*die Konstanten*)** use `UPPER_SNAKE_CASE` with the `final` **Keyword (*das Schlüsselwort*)** (e.g., `final double VAT_RATE = 0.19;`).

---

### Primitive Data Types (*die Primitiven Datentypen*)

Java has **8 Primitive Data Types (*die Primitiven Datentypen*)** that store simple values directly in memory:

| Data Type (*der Datentyp*) | Category & German Term (*deutscher Fachbegriff*) | Memory Size | Value Range / Examples |
| :--- | :--- | :--- | :--- |
| `byte` | Very small integer (*kleine Ganzzahl*) | 8-bit | `-128` to `127` |
| `short` | Short integer (*kurze Ganzzahl*) | 16-bit | `-32,768` to `32,767` |
| `int` | **Standard integer (*die Standard-Ganzzahl*)** | 32-bit | Approx. `-2 billion` to `+2 billion` (e.g., `42`, `-100`) |
| `long` | Large integer (*lange Ganzzahl*) | 64-bit | Huge whole numbers; append `L` (e.g., `9000000000L`) |
| `float` | Single-precision decimal (*einfache Gleitkommazahl*) | 32-bit | ~6–7 decimal digits; append `f` (e.g., `3.14f`) |
| `double` | **Standard decimal (*doppelte Gleitkommazahl*)** | 64-bit | ~15 decimal digits (e.g., `19.99`, `3.1415926535`) |
| `boolean` | **Truth value (*der Wahrheitswert*)** | 1-bit | Only `true` (*wahr*) or `false` (*falsch*) |
| `char` | **Single character (*das Einzelzeichen*)** | 16-bit | Single character in single quotes `' '` (e.g., `'A'`, `'€'`) |

### Reference Data Type: `String` (*der Referenzdatentyp `String`*)
Unlike primitive types, `String` (**String (*die Zeichenkette*)**) is a **Reference Data Type (*der Referenzdatentyp*)** (notice it starts with a capital `S` because it is a **Class (*die Klasse*)**). It stores sequences of characters inside double quotes `" "`:

```java
String courseName = "Java Journey"; // String (die Zeichenkette)
char grade = 'A';                   // char (das Einzelzeichen)
boolean isPassed = true;            // boolean (der Wahrheitswert)
```

---

## 3. Operators (*die Operatoren*) & Type Casting (*die Typumwandlung*)

### Arithmetic Operators (*die Arithmetischen Operatoren*)

| Operator | Name & German Term (*deutscher Fachbegriff*) | Example | Result |
| :---: | :--- | :--- | :--- |
| `+` | Addition (*die Addition*) / String Concatenation (*die Zeichenkettenverkettung*) | `5 + 3` / `"Hi " + 5` | `8` / `"Hi 5"` |
| `-` | Subtraction (*die Subtraktion*) | `10 - 4` | `6` |
| `*` | Multiplication (*die Multiplikation*) | `6 * 7` | `42` |
| `/` | Division (*die Division*) | `7 / 2` vs. `7.0 / 2` | `3` vs. `3.5` |
| `%` | Modulo / Remainder (*der Modulo-Operator / Restwert-Operator*) | `10 % 3` | `1` (since $10 = 3 \times 3 + 1$) |

> [!WARNING]
> **Watch out for Integer Division (*die Ganzzahldivision*)!**
> When both operands of `/` are integers (`int`), Java performs **Integer Division (*die Ganzzahldivision*)** and **discards the remainder** (it does NOT round—it cuts off the decimal part):
> ```java
> int wrongAverage = 9 / 2;         // Evaluates to 4 (the .5 is lost!)
> double rightAverage = 9.0 / 2.0;  // Evaluates to 4.5 (at least one operand is double)
> ```

### Compound Assignment & Increment/Decrement (*Zusammengesetzte Zuweisung & Inkrement/Dekrement*)

```java
int score = 10;
score += 5;  // Addition assignment (die Additionszuweisung): score = score + 5 (15)
score -= 3;  // Subtraction assignment (die Subtraktionszuweisung): score = score - 3 (12)
score *= 2;  // Multiplication assignment (die Multiplikationszuweisung): score = score * 2 (24)

score++;     // Increment Operator (der Inkrementoperator): adds 1 (25)
score--;     // Decrement Operator (der Dekrementoperator): subtracts 1 (24)
```

### Type Casting (*die Typumwandlung*)

1. **Implicit Type Casting / Widening (*die Implizite Typumwandlung*)**: Java automatically converts a smaller type into a larger type when no data can be lost (`int` $\rightarrow$ `double`):
   ```java
   int wholeNumber = 42;
   double decimalNumber = wholeNumber; // Implicit: becomes 42.0 automatically
   ```
2. **Explicit Type Casting / Narrowing (*die Explizite Typumwandlung*)**: When converting a larger type (`double`) into a smaller type (`int`), decimal places are lost. You must explicitly confirm this by writing `(targetType)` in front of the value:
   ```java
   double total = 19.99;
   int eurosOnly = (int) total; // Explicit Casting (die Explizite Typumwandlung) -> 19
   ```

---

## 4. Console Input & Output (*die Konsolenein- und -ausgabe*)

### Console Output (*die Konsolenausgabe*)
* `System.out.println(...)`: Prints text followed by a **Line Break (*der Zeilenumbruch*)**.
* `System.out.print(...)`: Prints text on the same line without a line break.
* `System.out.printf(...)`: Prints **Formatted Output (*die Formatierte Ausgabe*)** using placeholders like `%s` (String), `%d` (integer), and `%.2f` (floating-point rounded to 2 decimals), and `%n` (line break).

### Console Input (*die Konsoleneingabe*) with `Scanner`
To read input typed by the user in the terminal, we import `java.util.Scanner`:

```java
package milestone01;

import java.util.Scanner; // Import Statement (die Import-Anweisung)

public class ConsoleInputExample {
    public static void main(String[] args) {
        // Create Scanner Object (das Scanner-Objekt)
        Scanner scanner = new Scanner(System.in);

        System.out.print("Enter your name: ");
        String name = scanner.nextLine(); // Reads a whole line as String (die Zeichenkette)

        System.out.print("Enter your age: ");
        int age = scanner.nextInt();      // Reads an int (die Ganzzahl)

        System.out.print("Enter your hourly rate: ");
        double rate = scanner.nextDouble(); // Reads a double (die Gleitkommazahl)

        System.out.printf("Hello %s (Age: %d), Rate: %.2f EUR%n", name, age, rate);

        scanner.close(); // Close Scanner (den Scanner schließen)
    }
}
```

---

# 🛠️ Milestone 1 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files inside `src/main/java/milestone01` (or paste your code in the chat) and submit them for review before we unlock **Milestone 2**!

---

### ✏️ Exercise 1: Temperature & Time Converter (*der Temperatur- und Zeitumrechner*)
Create a file `Converter.java` with a `main` method (**Main Method (*die Hauptmethode*)**) that does two things:
1. **Temperature Conversion**:
   * Declare and initialize a `double` **Variable (*die Variable*)** `celsius = 24.5;`.
   * Calculate `double fahrenheit` using the formula:
     $$\text{Fahrenheit} = \text{Celsius} \times \frac{9.0}{5.0} + 32$$
     *(Make sure not to fall into the **Integer Division (*die Ganzzahldivision*)** trap with `9 / 5`!)*
2. **Seconds to Hours, Minutes, and Seconds**:
   * Declare an `int` variable `totalSeconds = 3665;`.
   * Use **Integer Division (*die Ganzzahldivision*)** `/` and the **Modulo Operator (*der Modulo-Operator*)** `%` to compute:
     * `int hours` (how many full hours are in `3665` seconds; hint: $1\text{ hour} = 3600\text{ seconds}$)
     * `int remainingSecondsAfterHours`
     * `int minutes` (how many full minutes are in the remaining seconds)
     * `int seconds` (the final leftover seconds)
   * Print both results clearly to the **Console (*die Konsole*)**.

---

### ✏️ Exercise 2: Type Casting & Circle Geometry (*die Typumwandlung & Kreisberechnung*)
Create a file `TypeCastingPractice.java` with a `main` method that:
1. Declares a **Constant (*die Konstante*)** `final double PI = 3.14159;`.
2. Declares an `int` variable `radius = 7;`.
3. Calculates the exact circle area (`double exactArea = PI * radius * radius;`).
4. Uses **Explicit Type Casting (*die Explizite Typumwandlung*)** to convert `exactArea` into an `int` variable named `truncatedArea`.
5. Prints the radius, the `exactArea` (`double`), and the `truncatedArea` (`int`) to the **Console (*die Konsole*)**.

---

### 🏆 Mini-Project 1: Freelancer Invoice Calculator (*der Rechnungsrechner für Freiberufler*)
Create a file `src/main/java/milestone01/InvoiceCalculator.java` that uses `Scanner` (**Console Input (*die Konsoleneingabe*)**) to generate a formatted freelancer invoice:
1. Define a **Constant (*die Konstante*)** for the German value-added tax (Mehrwertsteuer):
   ```java
   final double VAT_RATE = 0.19;
   ```
2. Prompt the user with `Scanner` to enter:
   * **Client Name** (`String` — **String (*die Zeichenkette*)**)
   * **Hours Worked** (`int` — **Integer (*die Ganzzahl*)**)
   * **Hourly Rate in EUR** (`double` — **Floating-Point Number (*die Gleitkommazahl*)**)
3. Calculate:
   * `double netTotal` (Hours Worked $\times$ Hourly Rate)
   * `double taxAmount` (`netTotal` $\times$ `VAT_RATE`)
   * `double grossTotal` (`netTotal` + `taxAmount`)
   * `int grossEurosOnly` (use **Explicit Type Casting (*die Explizite Typumwandlung*)** `(int)` on `grossTotal` to extract only the whole Euro amount).
4. Print a clean invoice summary to the **Console (*die Konsole*)** displaying the client name, hours worked, hourly rate, net amount, 19% VAT amount, gross total, and whole-Euro amount.
