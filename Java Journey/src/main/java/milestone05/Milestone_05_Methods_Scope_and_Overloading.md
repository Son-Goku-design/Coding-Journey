# 🚀 Milestone 5: Methods (*die Methoden*), Scope (*der Gültigkeitsbereich*) & Overloading (*die Methodenüberladung*)

> **Phase 1: Basics (*die Grundlagen*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md) | Previous: [Milestone 4](../milestone04/Milestone_04_Arrays_and_Strings.md) | Next: [Milestone 6](../milestone06/Milestone_06_Classes_Objects_and_Constructors.md)

---

## 🇩🇪 Milestone 5 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Method | *die Methode / die Funktion* |
| Method Declaration / Header | *der Methodenkopf / die Methodendeklaration* |
| Method Body | *der Methodenrumpf / Methodenkörper* |
| Method Signature | *die Methodensignatur* (Name + Parameter Types) |
| Method Call / Invocation | *der Methodenaufruf* |
| Parameter (Formal Parameter) | *der Parameter / der formale Parameter* |
| Argument (Actual Parameter) | *das Argument / der aktuelle Parameter / Übergabewert* |
| Return Type | *der Rückgabetyp* |
| Return Value | *der Rückgabewert* |
| Return Statement | *die Rückgabeanweisung* (`return`) |
| `void` (No return value) | *ohne Rückgabewert* (`void` = *leer*) |
| Call by Value (Pass by Value) | *die Wertübergabe* (*Call-by-Value*) |
| Variable Scope | *der Gültigkeitsbereich / die Sichtbarkeit von Variablen* |
| Local Variable | *die Lokale Variable* |
| Method Overloading | *die Methodenüberladung* |
| Recursion | *die Rekursion / der Selbstaufruf* |
| Base Case (in Recursion) | *der Basisfall / die Abbruchbedingung der Rekursion* |

---

## 1. What is a Method? (*Was ist eine Methode?*)

A **Method (*die Methode*)** is a reusable, named block of code that performs a specific task. Instead of writing a 500-line `main` method, we break problems down into small, well-named methods (**Modularization (*die Modularisierung*)**).

### Anatomy of a Method (*der Aufbau einer Methode*)

```java
package milestone05;

public class MethodAnatomy {

    // Method Header (der Methodenkopf)
    public static double calculateCircleArea(double radius) {
        // Method Body (der Methodenrumpf)
        double area = 3.14159 * radius * radius; // Local Variable (die lokale Variable)
        return area; // Return Statement (die Rückgabeanweisung)
    }

    public static void main(String[] args) {
        // Method Call (der Methodenaufruf) with Argument (das Argument) 5.0
        double result = calculateCircleArea(5.0);
        System.out.println("Area: " + result);
    }
}
```

1. **Modifiers (*die Modifikatoren*)**: `public static` (we use `static` so we can call the method directly from `main` without creating an object yet).
2. **Return Type (*der Rückgabetyp*)**: The data type of the result returned by the method (`double` above). If a method performs an action without returning anything, its return type is **`void` (*ohne Rückgabewert*)**.
3. **Method Name (*der Methodenname*)**: Written in `camelCase` starting with a verb (e.g., `calculateCircleArea`, `printReceipt`, `isValidPassword`).
4. **Parameter List (*die Parameterliste*)**: Variables declared in parentheses `(double radius)` that receive input when the method is called.
5. **Method Signature (*die Methodensignatur*)**: Consists of the **method name** + the **parameter types in order** (e.g., `calculateCircleArea(double)`).

---

## 2. Parameters (*die Parameter*) vs. Arguments (*die Argumente*)

Beginners often mix up these two terms:
* **Parameter (*der formale Parameter*)**: The placeholder variable inside the **Method Header (*der Methodenkopf*)**, e.g., `(int a, int b)`.
* **Argument (*das Argument / der Übergabewert*)**: The actual value passed into the method during a **Method Call (*der Methodenaufruf*)**, e.g., `add(10, 25)`.

```java
// 'name' and 'times' are Parameters (die Parameter)
public static void greetUser(String name, int times) {
    for (int i = 0; i < times; i++) {
        System.out.println("Hallo, " + name + "!");
    }
}

// "Gokul" and 3 are Arguments (die Argumente)
greetUser("Gokul", 3);
```

---

## 3. Call by Value (*die Wertübergabe*) & Variable Scope (*der Gültigkeitsbereich*)

### Variable Scope (*der Gültigkeitsbereich*)
A **Local Variable (*die Lokale Variable*)** declared inside a method or block `{ ... }` only exists inside that exact block. Once the method finishes, its local variables are destroyed from the **Call Stack (*der Aufrufstapel*)**.

### Call by Value (*die Wertübergabe*)
Java **always** passes arguments using **Call by Value (*die Wertübergabe*)**:
* When you pass a **Primitive Data Type (*der Primitive Datentyp*)** (like `int x = 10`) to a method, Java passes a **copy** of the value `10`. Modifying the parameter inside the method **never** changes the original variable `x` in `main`!
* When you pass an **Array (*das Array*)** or **Object (*das Objekt*)**, Java passes a copy of the **Memory Reference (*die Speicheradresse / Referenz*)** pointing to the same array in memory—so modifying `array[0] = 99` inside the method **does** change the array's element!

```java
public static void tryToChangePrimitive(int number) {
    number = 999; // Only changes the local copy!
}

public static void changeFirstElement(int[] arr) {
    arr[0] = 999; // Modifies the actual array on the Heap!
}
```

---

## 4. Method Overloading (*die Methodenüberladung*)

Java allows multiple methods in the same class to share the **exact same name**, as long as their **Parameter Lists (*die Parameterlisten*)** differ in the **number**, **types**, or **order** of parameters. This is called **Method Overloading (*die Methodenüberladung*)**.

```java
public class Calculator {

    // 1. Adds two ints
    public static int add(int a, int b) {
        return a + b;
    }

    // 2. Overloaded: Adds two doubles
    public static double add(double a, double b) {
        return a + b;
    }

    // 3. Overloaded: Adds three ints
    public static int add(int a, int b, int c) {
        return a + b + c;
    }
}
```
> [!NOTE]
> Changing *only* the **Return Type (*der Rückgabetyp*)** is **not** enough to overload a method, because the return type is not part of the **Method Signature (*die Methodensignatur*)**.

---

## 5. Introduction to Recursion (*die Rekursion*)

A method that calls itself is called **Recursive (*rekursiv*)**. Every recursive method **must** have:
1. A **Base Case (*der Basisfall / die Abbruchbedingung*)** that stops the recursion.
2. A **Recursive Step (*der Rekursionsschritt*)** that reduces the problem toward the base case.

```java
// Factorial (die Fakultät): n! = n * (n - 1)!
public static long factorial(int n) {
    if (n <= 1) {
        return 1; // Base Case (der Basisfall)
    }
    return n * factorial(n - 1); // Recursive Call (der rekursive Aufruf)
}
```

---

# 🛠️ Milestone 5 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in `src/main/java/milestone05`.

---

### ✏️ Exercise 1: Geometry Overloading (*Methodenüberladung für Geometrie*)
Create `src/main/java/milestone05/AreaCalculator.java` with three overloaded `calculateArea` methods (**Method Overloading (*die Methodenüberladung*)**):
1. `public static double calculateArea(double side)` $\rightarrow$ returns the area of a square ($\text{side}^2$).
2. `public static double calculateArea(double length, double width)` $\rightarrow$ returns the area of a rectangle ($\text{length} \times \text{width}$).
3. `public static double calculateArea(double base, double height, boolean isTriangle)` $\rightarrow$ returns $\frac{\text{base} \times \text{height}}{2.0}$ if `isTriangle` is `true`, otherwise $\text{base} \times \text{height}$.
4. Call all three methods from `main` and print their results.

---

### ✏️ Exercise 2: Prime Checker & Recursive Power (*Primzahlprüfer & Rekursive Potenz*)
Create `src/main/java/milestone05/MathUtilities.java` with:
1. `public static boolean isPrime(int n)`: Returns `true` if `n` is a prime number (*die Primzahl*, only divisible by `1` and itself, and `n >= 2`), otherwise `false`.
2. `public static long power(int base, int exponent)`: A **Recursive Method (*die rekursive Methode*)** that calculates $\text{base}^{\text{exponent}}$ (Base case: when `exponent == 0`, return `1`; Recursive step: `return base * power(base, exponent - 1);`).
3. Test both methods inside `main` (e.g., print all primes between `1` and `50`, and compute `power(2, 10)`).

---

### 🏆 Mini-Project 5: Modular Password Security & Expense Analyzer (*Modularer Passwort- & Ausgaben-Analysator*)
Create `src/main/java/milestone05/ModularToolkit.java` that uses well-structured helper methods (no giant `main` method!):
1. Write `public static boolean isStrongPassword(String password)` that returns `true` only if the password:
   * Has at least `8` characters (`password.length() >= 8`)
   * Contains at least one digit (`'0'`–`'9'`)
   * Contains at least one uppercase letter (`'A'`–`'Z'`)
2. Write `public static double calculateTotal(double[] expenses)` that returns the sum of an array of expenses.
3. Write `public static double applyDiscount(double amount, double discountPercent)` and overload it with `public static double applyDiscount(double amount, int voucherCode)` (if `voucherCode == 2026`, subtract `15.00 EUR`).
4. In `main`, test your password validator and run a sample expense array through your calculation and overloaded discount methods!
