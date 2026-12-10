# 🚀 Milestone 2: Control Flow (*der Kontrollfluss*) — Conditional Statements (*die Bedingten Anweisungen*) & Boolean Logic (*die Boolesche Logik*)

> **Phase 1: Basics (*die Grundlagen*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md) | Previous: [Milestone 1](../milestone01/Milestone_01_Variables_DataTypes_Operators.md) | Next: [Milestone 3](../milestone03/Milestone_03_Loops_and_Iteration.md)

---

## 🇩🇪 Milestone 2 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Control Flow | *der Kontrollfluss / der Programmablauf* |
| Condition | *die Bedingung* |
| Boolean Expression | *der Boolesche Ausdruck* |
| Truth Value | *der Wahrheitswert* (`true` = *wahr*, `false` = *falsch*) |
| Comparison / Relational Operator | *der Vergleichsoperator* (`==`, `!=`, `<`, `>`, `<=`, `>=`) |
| Equality Operator | *der Gleichheitsoperator* (`==`) |
| Inequality Operator | *der Ungleichheitsoperator* (`!=`) |
| Logical Operator | *der Logische Operator* (`&&`, `||`, `!`, `^`) |
| Logical AND | *das Logische UND / die Konjunktion* (`&&`) |
| Logical OR | *das Logische ODER / die Disjunktion* (`||`) |
| Logical NOT / Negation | *das Logische NICHT / die Negation* (`!`) |
| Exclusive OR (XOR) | *das Exklusive ODER / die Kontravalenz* (`^`) |
| Short-Circuit Evaluation | *die Kurzschlussauswertung* |
| De Morgan's Laws | *die De-Morganschen Gesetze* |
| Conditional Statement / Branching | *die Bedingte Anweisung / die Verzweigung* |
| If-Else Statement | *die Wenn-Dann-Sonst-Anweisung* (`if-else`) |
| Nested Condition | *die Verschachtelte Bedingung* |
| Ternary Conditional Operator | *der Ternäre Operator / Bedingungsoperator* (`? :`) |
| Switch Statement / Case Distinction | *die Switch-Anweisung / die Fallunterscheidung* |
| Default Case | *der Standardfall* (`default`) |
| Fall-Through | *das Durchfallen (in einer Switch-Anweisung)* |

---

## 1. Comparison Operators (*die Vergleichsoperatoren*)

Up until now, our programs executed strictly from top to bottom. To make decisions (**Branching (*die Verzweigung*)**), we first need to compare values. Every comparison produces a **Boolean Expression (*der Boolesche Ausdruck*)** that evaluates to a **Truth Value (*der Wahrheitswert*)**: either `true` (*wahr*) or `false` (*falsch*).

| Operator | Meaning & German Term (*deutscher Fachbegriff*) | Example (`a = 10, b = 20`) | Result (`boolean`) |
| :---: | :--- | :--- | :---: |
| `==` | Equal to (*gleich* — **der Gleichheitsoperator**) | `a == b` | `false` |
| `!=` | Not equal to (*ungleich* — **der Ungleichheitsoperator**) | `a != b` | `true` |
| `<` | Less than (*kleiner als*) | `a < b` | `true` |
| `>` | Greater than (*größer als*) | `a > b` | `false` |
| `<=` | Less than or equal to (*kleiner oder gleich*) | `a <= 10` | `true` |
| `>=` | Greater than or equal to (*größer oder gleich*) | `b >= 25` | `false` |

> [!CAUTION]
> **Never confuse `=` with `==`!**
> * `=` is the **Assignment Operator (*der Zuweisungsoperator*)**: `int x = 5;` stores `5` inside `x`.
> * `==` is the **Equality Operator (*der Gleichheitsoperator*)**: `x == 5` asks whether `x` is equal to `5`.
> * **Comparing Strings (*Zeichenketten vergleichen*)**: Never use `==` to compare two `String` values! Because `String` is a **Reference Data Type (*der Referenzdatentyp*)**, always use `.equals()` instead:
>   ```java
>   String role = "admin";
>   boolean isAdmin = role.equals("admin"); // Correct! Evaluates to true
>   ```

---

## 2. Boolean Logic (*die Boolesche Logik*) & Logical Operators (*die Logischen Operatoren*)

Often, a single check isn't enough. We combine multiple **Conditions (*die Bedingungen*)** using **Logical Operators (*die Logischen Operatoren*)**:

| Operator | Name & German Term (*deutscher Fachbegriff*) | Rule |
| :---: | :--- | :--- |
| `&&` | **Logical AND (*das Logische UND*)** | `true` **only if BOTH** sides are `true`. |
| `\|\|` | **Logical OR (*das Logische ODER*)** | `true` **if AT LEAST ONE** side is `true`. |
| `!` | **Logical NOT (*das Logische NICHT / die Negation*)** | Flips `true` to `false`, and `false` to `true`. |
| `^` | **Logical XOR (*das Exklusive ODER*)** | `true` if **EXACTLY ONE** side is `true` (both cannot be `true`). |

### Truth Table (*die Wahrheitstabelle*)

| `A` | `B` | `!A` (NOT) | `A && B` (AND) | `A \|\| B` (OR) | `A ^ B` (XOR) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `false` | `false` | `true` | `false` | `false` | `false` |
| `false` | `true` | `true` | `false` | `true` | `true` |
| `true` | `false` | `false` | `false` | `true` | `true` |
| `true` | `true` | `false` | `true` | `true` | `false` |

### Short-Circuit Evaluation (*die Kurzschlussauswertung*)
Java evaluates `&&` and `||` lazily from left to right:
* In `condition1 && condition2`: If `condition1` is already `false`, the entire AND expression **must** be `false`. Java skips evaluating `condition2` completely!
* In `condition1 || condition2`: If `condition1` is already `true`, the entire OR expression **must** be `true`. Java skips evaluating `condition2`!

### De Morgan's Laws (*die De-Morganschen Gesetze*)
When you negate a combined boolean expression with `!` (**Negation (*die Negation*)**), you must flip `&&` to `||` (or `||` to `&&`) and negate each individual part:
* `!(A && B)` is logically identical to `(!A) || (!B)`
* `!(A || B)` is logically identical to `(!A) && (!B)`

```java
// Example: A store is open if it is NOT weekend AND NOT a holiday:
boolean isOpen1 = !(isWeekend || isHoliday);
boolean isOpen2 = !isWeekend && !isHoliday; // Equivalent by De Morgan's Law!
```

---

## 3. Conditional Statements (*die Bedingten Anweisungen*): `if`, `else if`, `else`

An **If-Else Statement (*die Wenn-Dann-Sonst-Anweisung*)** directs the **Control Flow (*der Kontrollfluss*)** into different **Branches (*die Verzweigungen*)** depending on which condition is `true`:

```java
package milestone02;

public class GradingExample {
    public static void main(String[] args) {
        int points = 82;

        // If-Else-If Ladder (die mehrstufige Fallunterscheidung)
        if (points >= 90) {
            System.out.println("Note 1: Sehr gut (Very Good)");
        } else if (points >= 75) {
            System.out.println("Note 2: Gut (Good)");
        } else if (points >= 60) {
            System.out.println("Note 3: Befriedigend (Satisfactory)");
        } else if (points >= 50) {
            System.out.println("Note 4: Ausreichend (Sufficient - Passed)");
        } else {
            // Default / Fallback Branch (der Sonst-Zweig)
            System.out.println("Note 5: Nicht bestanden (Failed)");
        }
    }
}
```

### The Ternary Operator (*der Ternäre Operator* `? :`)
For simple `if-else` assignments, you can use the compact **Ternary Operator (*der Ternäre Operator*)**:
```java
// Syntax: condition ? valueIfTrue : valueIfFalse
int age = 20;
String ticketCategory = (age >= 18) ? "Adult (Erwachsener)" : "Child (Kind)";
```

---

## 4. The `switch` Statement & Modern `switch` Expression (*die Switch-Anweisung & der Switch-Ausdruck*)

When you are checking a single variable against multiple fixed values (**Case Distinction (*die Fallunterscheidung*)**), `switch` is much cleaner than a long `if-else-if` chain.

### Classic `switch` Statement (*die klassische Switch-Anweisung*)
Requires `break` (**Break Statement (*die Abbruchanweisung*)**) at the end of each `case` (**Case (*der Fall*)**) to prevent **Fall-Through (*das Durchfallen*)** into the next case:

```java
int dayNumber = 3;

switch (dayNumber) {
    case 1:
        System.out.println("Montag");
        break;
    case 2:
        System.out.println("Dienstag");
        break;
    case 3:
        System.out.println("Mittwoch");
        break;
    default: // Default Case (der Standardfall)
        System.out.println("Anderer Tag");
        break;
}
```

### Modern Java `switch` with Arrow Syntax (`->`) (*der moderne Switch-Ausdruck*)
Introduced in modern Java (Java 14+), the arrow syntax `->` eliminates accidental **Fall-Through (*das Durchfallen*)** (no `break` needed!) and can even return a value directly:

```java
int dayOfWeek = 6;

String dayType = switch (dayOfWeek) {
    case 1, 2, 3, 4, 5 -> "Workday (Werktag)";
    case 6, 7          -> "Weekend (Wochenende)";
    default            -> "Invalid day (Ungültiger Tag)";
};

System.out.println(dayType);
```

---

# 🛠️ Milestone 2 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in `src/main/java/milestone02` and submit them once you finish Milestone 1 & Milestone 2!

---

### ✏️ Exercise 1: Leap Year & De Morgan Checker (*der Schaltjahr- und Logikprüfer*)
Create `src/main/java/milestone02/LeapYearChecker.java` with a `main` method that:
1. Reads an `int year` from the user via `Scanner`.
2. Determines whether `year` is a **Leap Year (*das Schaltjahr*)** in a single `boolean isLeapYear` **Boolean Expression (*der Boolesche Ausdruck*)** using `&&`, `||`, and `%` (**Modulo (*der Modulo-Operator*)**):
   * Rule: A year is a leap year if it is divisible by `4` **AND** (**NOT** divisible by `100` **OR** divisible by `400`).
   * Examples: `2024` $\rightarrow$ `true`, `1900` $\rightarrow$ `false`, `2000` $\rightarrow$ `true`, `2025` $\rightarrow$ `false`.
3. Prints the result using an `if-else` statement (**Conditional Statement (*die Bedingte Anweisung*)**).

---

### ✏️ Exercise 2: German Grading Scale with Modern `switch` (*Notenauswertung mit Switch*)
Create `src/main/java/milestone02/GradeEvaluator.java` with a `main` method that:
1. Asks the user to enter an integer grade `int grade` from `1` to `5`.
2. Uses a modern `switch` expression (`->`) with a `default` **Default Case (*der Standardfall*)** to map the number to its official German description:
   * `1` $\rightarrow$ `"Sehr gut (Very Good)"`
   * `2` $\rightarrow$ `"Gut (Good)"`
   * `3` $\rightarrow$ `"Befriedigend (Satisfactory)"`
   * `4` $\rightarrow$ `"Ausreichend (Sufficient)"`
   * `5` $\rightarrow$ `"Nicht bestanden (Failed)"`
   * `default` $\rightarrow$ `"Ungültige Note! Bitte 1 bis 5 eingeben."`
3. Uses the **Ternary Operator (*der Ternäre Operator*)** `? :` to print `"Status: Bestanden"` if `grade >= 1 && grade <= 4`, or `"Status: Nicht bestanden"` otherwise.

---

### 🏆 Mini-Project 2: Cinema Ticket & Tariff Calculator (*der Kinoticket- und Tarifrechner*)
Create `src/main/java/milestone02/CinemaTicketCalculator.java` that combines variables, constants, `Scanner`, `if-else`, boolean logic, and `switch`:
1. Ask the user via `Scanner` for:
   * `int age` (Customer's age)
   * `boolean isStudent` (`true` or `false`)
   * `int dayOfWeek` (`1` = Monday ... `7` = Sunday)
   * `boolean is3DMovie` (`true` or `false`)
2. Determine the **Base Price (*der Grundpreis*)** using `if - else if - else`:
   * Under 6 years (`age < 6`): `0.00 EUR` (Free admission!)
   * Child (`age <= 12`): `6.50 EUR`
   * Senior (`age >= 65`): `8.00 EUR`
   * Adult (`13` to `64`): `12.00 EUR`
3. Apply Discounts & Surcharges (*Rabatte & Zuschläge*) only if `basePrice > 0`:
   * **Student Discount (*der Studentenrabatt*)**: If the person is an Adult (`age >= 13 && age < 65`) **AND** `isStudent` is `true`, subtract `2.50 EUR`.
   * **Cinema Day (*der Kinotag*)**: Use a `switch` statement on `dayOfWeek`: on Tuesday (`2`) or Thursday (`4`), apply a `2.00 EUR` discount. On Saturday (`6`) or Sunday (`7`), add a `1.50 EUR` weekend surcharge.
   * **3D Surcharge (*der 3D-Zuschlag*)**: Use the **Ternary Operator (*der Ternäre Operator*)** to add `3.00 EUR` if `is3DMovie` is `true`, otherwise `0.00 EUR`.
4. Print a complete, itemized ticket receipt to the **Console (*die Konsole*)**.
