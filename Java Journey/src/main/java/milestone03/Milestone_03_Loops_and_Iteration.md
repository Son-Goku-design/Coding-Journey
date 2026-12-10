# 🚀 Milestone 3: Loops (*die Schleifen*) & Iteration (*die Iteration*)

> **Phase 1: Basics (*die Grundlagen*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md) | Previous: [Milestone 2](../milestone02/Milestone_02_Control_Flow_and_Boolean_Logic.md) | Next: [Milestone 4](../milestone04/Milestone_04_Arrays_and_Strings.md)

---

## 🇩🇪 Milestone 3 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Loop | *die Schleife* |
| Iteration (single pass) | *die Iteration / der Schleifendurchlauf* |
| Loop Header | *der Schleifenkopf* |
| Loop Body | *der Schleifenrumpf / Schleifenkörper* |
| Loop Condition / Termination Condition | *die Schleifenbedingung / die Abbruchbedingung* |
| Counter Variable / Loop Variable | *die Zählvariable / die Laufvariable* |
| `while` Loop (Pre-test loop) | *die kopfgesteuerte While-Schleife* |
| `do-while` Loop (Post-test loop) | *die fußgesteuerte Do-While-Schleife* |
| `for` Loop (Count-controlled loop) | *die Zählschleife / die For-Schleife* |
| Infinite Loop | *die Endlosschleife* |
| Nested Loop | *die Verschachtelte Schleife* |
| Loop Control Statement | *die Schleifensteuerungsanweisung* |
| `break` (Exit loop immediately) | *der Schleifenabbruch* (`break`) |
| `continue` (Skip current iteration) | *das Überspringen eines Durchlaufs* (`continue`) |
| Accumulator Variable | *die Akkumulator-Variable / Summenvariable* |

---

## 1. Why Loops? (*Warum Schleifen?*)

When you need to execute a **Block (*der Anweisungsblock*)** of code repeatedly, copying and pasting code violates the **DRY Principle (*Don't Repeat Yourself — Wiederhole dich nicht*)**. Instead, we use a **Loop (*die Schleife*)**, which repeats a **Loop Body (*der Schleifenrumpf*)** as long as a **Loop Condition (*die Schleifenbedingung*)** remains `true`. Each single repetition is called an **Iteration (*die Iteration / der Schleifendurchlauf*)**.

---

## 2. The `while` Loop (*die kopfgesteuerte While-Schleife*)

The `while` loop is a **Pre-Test Loop (*kopfgesteuerte Schleife*)**: it checks the **Condition (*die Bedingung*)** in the **Loop Header (*der Schleifenkopf*)** *before* every **Iteration (*der Schleifendurchlauf*)**.
* If the condition is initially `false`, the **Loop Body (*der Schleifenrumpf*)** executes **zero times**.
* Best used when you **do not know in advance** how many iterations you will need.

```java
package milestone03;

public class WhileLoopDemo {
    public static void main(String[] args) {
        int countdown = 5; // Counter Variable (die Zählvariable)

        // Loop Header (der Schleifenkopf) with Loop Condition (die Schleifenbedingung)
        while (countdown > 0) {
            // Loop Body (der Schleifenrumpf)
            System.out.println("T-minus " + countdown);
            countdown--; // Decrement (das Dekrement) - crucial to avoid an Infinite Loop!
        }

        System.out.println("Liftoff! (Start!)");
    }
}
```

> [!WARNING]
> **Beware of the Infinite Loop (*die Endlosschleife*)!**
> If you forget to update the variable inside the loop so that the **Loop Condition (*die Schleifenbedingung*)** eventually becomes `false`, your program will run forever until you stop it manually.

---

## 3. The `do-while` Loop (*die fußgesteuerte Do-While-Schleife*)

The `do-while` loop is a **Post-Test Loop (*fußgesteuerte Schleife*)**: it executes the **Loop Body (*der Schleifenrumpf*)** *first*, and only checks the **Condition (*die Bedingung*)** at the bottom.
* This guarantees that the loop body runs **at least once**, even if the condition is `false`.
* Ideal for **Input Validation (*die Eingabevalidierung*)** and interactive **Console Menus (*die Konsolenmenüs*)**.

```java
import java.util.Scanner;

public class DoWhileDemo {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int secretPin = 1234;
        int enteredPin;

        do {
            System.out.print("Bitte PIN eingeben (Enter PIN): ");
            enteredPin = scanner.nextInt();
        } while (enteredPin != secretPin); // Note the required Semicolon (das Semikolon)!

        System.out.println("Zugriff gewährt! (Access granted!)");
    }
}
```

---

## 4. The `for` Loop (*die Zählschleife / For-Schleife*)

When you **know exactly how many times** a loop should run, use the `for` loop (**Count-Controlled Loop (*die Zählschleife*)**). Its **Loop Header (*der Schleifenkopf*)** combines three parts separated by semicolons:

```java
for (Initialization; Condition; Update) {
    // Loop Body (der Schleifenrumpf)
}
```

1. **Initialization (*die Initialisierung*)**: Executed **once** at the very beginning (e.g., `int i = 1`). Here `i` is the **Counter Variable (*die Zählvariable / Laufvariable*)**.
2. **Condition (*die Schleifenbedingung*)**: Checked **before** each iteration (e.g., `i <= 5`).
3. **Update (*die Aktualisierung / Schrittweite*)**: Executed **at the end** of each iteration (e.g., `i++`).

```java
int sum = 0; // Accumulator Variable (die Summenvariable)

for (int i = 1; i <= 5; i++) {
    sum += i;
    System.out.println("Iteration " + i + " -> Current sum: " + sum);
}
// Output: 1, 3, 6, 10, 15
```

---

## 5. Nested Loops (*die Verschachtelten Schleifen*) & Loop Control (`break` & `continue`)

### Nested Loops (*die Verschachtelten Schleifen*)
You can place one loop inside another. For **every single iteration** of the **Outer Loop (*die äußere Schleife*)**, the **Inner Loop (*die innere Schleife*)** runs from start to finish:

```java
// Prints a 3x3 multiplication grid (das Einmaleins-Gitter)
for (int row = 1; row <= 3; row++) {           // Outer Loop (die äußere Schleife)
    for (int col = 1; col <= 3; col++) {       // Inner Loop (die innere Schleife)
        System.out.print((row * col) + "\t");
    }
    System.out.println(); // New line after each row
}
```

### Loop Control Statements (*die Schleifensteuerungsanweisungen*)
* **`break` (*der Schleifenabbruch*)**: Immediately terminates the entire loop and jumps to the code after the loop.
* **`continue` (*das Überspringen*)**: Immediately stops the *current* **Iteration (*der Schleifendurchlauf*)** and jumps straight to the next iteration.

```java
for (int i = 1; i <= 10; i++) {
    if (i % 2 == 0) {
        continue; // Skip even numbers (gerade Zahlen überspringen)
    }
    if (i > 7) {
        break;    // Stop loop completely once i > 7 (Schleife komplett abbrechen)
    }
    System.out.print(i + " "); // Prints: 1 3 5 7
}
```

---

# 🛠️ Milestone 3 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in `src/main/java/milestone03`.

---

### ✏️ Exercise 1: FizzBuzz & Sum of Multiples (*FizzBuzz & Vielfachensumme*)
Create `src/main/java/milestone03/FizzBuzzLoops.java` with a `main` method that:
1. Uses a `for` loop (**Count-Controlled Loop (*die Zählschleife*)**) with a **Counter Variable (*die Laufvariable*)** `i` from `1` to `30`:
   * If `i` is divisible by both `3` and `5`, print `"FizzBuzz"`.
   * Else if `i` is divisible by `3`, print `"Fizz"`.
   * Else if `i` is divisible by `5`, print `"Buzz"`.
   * Otherwise, print the number `i`.
2. Uses an **Accumulator Variable (*die Summenvariable*)** `int evenSum = 0` inside a `while` loop (**Pre-Test Loop (*die kopfgesteuerte Schleife*)**) to sum up all even numbers between `1` and `100` (inclusive) and prints the final sum (`2550`).

---

### ✏️ Exercise 2: Pyramid Pattern & Digit Sum (*Pyramidenmuster & Quersumme*)
Create `src/main/java/milestone03/NumberPatterns.java` with a `main` method that:
1. **Digit Sum (*die Quersumme*)**: Ask the user for a positive integer `int number` (e.g., `4729`). Use a `while (number > 0)` loop with `% 10` (to extract the last digit) and `/ 10` (**Integer Division (*die Ganzzahldivision*)** to remove the last digit) to calculate and print the sum of its digits ($4 + 7 + 2 + 9 = 22$).
2. **Star Triangle (*das Sternchendreieck*)**: Ask the user for `int height` (e.g., `5`) and use **Nested Loops (*die Verschachtelten Schleifen*)** to print a right-angled triangle of `*` characters:
   ```text
   *
   **
   ***
   ****
   *****
   ```

---

### 🏆 Mini-Project 3: Interactive ATM Simulator (*der Bankautomat-Simulator*)
Create `src/main/java/milestone03/AtmSimulator.java` that combines `do-while`, `while`, `switch`, `if-else`, `break`, and `Scanner`:
1. Start with `double balance = 1000.00;` (**Account Balance (*der Kontostand*)**).
2. Display a repeating menu inside a `do-while` loop (**Post-Test Loop (*die fußgesteuerte Schleife*)**):
   * `1` — Check Balance (*Kontostand anzeigen*)
   * `2` — Deposit Money (*Geld einzahlen*)
   * `3` — Withdraw Money (*Geld abheben*)
   * `4` — Calculate Compound Interest Preview (*Zinseszins-Vorschau berechnen*)
   * `0` — Exit (*Beenden*)
3. Handle each option using `switch`:
   * **Option 2 (Deposit)**: Reject negative or zero amounts (`<= 0`); otherwise add to `balance`.
   * **Option 3 (Withdraw)**: Reject amounts `<= 0` or greater than `balance` (*Insufficient funds / Unzureichende Deckung*); otherwise subtract from `balance`.
   * **Option 4 (Interest Preview)**: Ask for `int years` and `double annualRatePercent` (e.g., `4.5`). Use a `for` loop from year `1` to `years` to calculate and print how the current `balance` would grow year by year without modifying the actual account `balance`.
   * **Option 0 (Exit)**: Print a goodbye message and terminate the loop.
