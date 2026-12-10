# 🚀 Milestone 4: Arrays (*die Felder / das Array*) & Strings (*die Zeichenketten*)

> **Phase 1: Basics (*die Grundlagen*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md) | Previous: [Milestone 3](../milestone03/Milestone_03_Loops_and_Iteration.md) | Next: [Milestone 5](../milestone05/Milestone_05_Methods_Scope_and_Overloading.md)

---

## 🇩🇪 Milestone 4 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Array | *das Array / das Feld / die Reihung* |
| Element | *das Element / der Feldeintrag* |
| Index (zero-based) | *der Index (nullbasiert)* |
| Array Length | *die Array-Länge / die Feldlänge* (`array.length`) |
| Array Literal / Initializer | *die Array-Initialisierungsliste* (`{ 1, 2, 3 }`) |
| Index Out of Bounds Exception | *der Index-Überschreitungsfehler* (`ArrayIndexOutOfBoundsException`) |
| Enhanced `for-each` Loop | *die Erweiterte For-Schleife / For-Each-Schleife* |
| Multidimensional Array (2D Array / Matrix) | *das Mehrdimensionale Array / die Matrix* (`int[][]`) |
| String | *die Zeichenkette* (`String`) |
| Immutability (Immutable) | *die Unveränderlichkeit (unveränderlich)* |
| Substring | *die Teilzeichenkette* (`substring()`) |
| String Pool | *der String-Pool (Speicherbereich für Zeichenketten)* |
| Mutable String Builder | *der veränderbare Zeichenkettenpuffer* (`StringBuilder`) |

---

## 1. One-Dimensional Arrays (*die Eindimensionalen Arrays / Felder*)

Imagine storing the exam scores of 30 students. Creating 30 separate variables (`score1`, `score2`, ..., `score30`) would be unmanageable.

An **Array (*das Array / das Feld*)** is a **Reference Data Type (*der Referenzdatentyp*)** that stores a fixed-size sequence of **Elements (*die Elemente*)** of the **exact same Data Type (*der Datentyp*)** in contiguous memory.

### Creating and Initializing an Array (*ein Array deklarieren und initialisieren*)

**Option A: When you know the size, and want to fill the elements later:**
```java
// Allocates space for 5 integers (default value for int is 0)
int[] numbers = new int[5];
```

**Option B: When you already know the values (**Array Initializer (*die Initialisierungsliste*)**):**
```java
int[] temperatures = { 18, 22, 25, 19, 21 };
```

### Zero-Based Indexing (*die Nullbasierte Indizierung*)
Every **Element (*das Element*)** is accessed via its **Index (*der Index*)** in square brackets `[index]`.
* The **first element** always has **Index `0`**.
* The **last element** always has **Index `array.length - 1`**.

```java
String[] cities = { "München", "Berlin", "Hamburg", "Ulm" };

System.out.println(cities[0]);        // "München" (First element)
System.out.println(cities.length);    // 4 (Array Length - die Array-Länge)
System.out.println(cities[cities.length - 1]); // "Ulm" (Last element)

cities[2] = "Stuttgart";              // Overwrites "Hamburg" with "Stuttgart"
```

> [!CAUTION]
> **`ArrayIndexOutOfBoundsException` (*der Index-Überschreitungsfehler*)**
> If an array has length `4`, valid indices are `0`, `1`, `2`, and `3`. Accessing `cities[4]` or `cities[-1]` will crash your program at runtime with an `ArrayIndexOutOfBoundsException`!

---

## 2. Iterating Over Arrays (*Arrays mit Schleifen durchlaufen*)

### 1. Standard `for` Loop (*die klassische Zählschleife*)
Use this when you need the **Index (*der Index*)** or when you want to **modify** array elements:
```java
double[] prices = { 10.0, 20.0, 30.0 };

for (int i = 0; i < prices.length; i++) {
    prices[i] = prices[i] * 1.19; // Modify element at index i
    System.out.println("Index " + i + ": " + prices[i]);
}
```

### 2. Enhanced `for-each` Loop (*die Erweiterte For-Each-Schleife*)
Use this for clean, read-only traversal when you don't need the index:
```java
// Read as: "For each double 'price' in 'prices'"
for (double price : prices) {
    System.out.println("Price: " + price);
}
```

---

## 3. Multidimensional Arrays (*die Mehrdimensionalen Arrays / Matrizen*)

A **Two-Dimensional Array (*das zweidimensionale Array / die Matrix*)** is an "array of arrays", organized in **Rows (*die Zeilen*)** and **Columns (*die Spalten*)**:

```java
// 3 Rows (Zeilen) x 3 Columns (Spalten)
int[][] matrix = {
    { 1, 2, 3 },
    { 4, 5, 6 },
    { 7, 8, 9 }
};

// Accessing row 1, column 2 (value 6)
System.out.println(matrix[1][2]);

// Iterating with Nested Loops (Verschachtelte Schleifen)
for (int row = 0; row < matrix.length; row++) {
    for (int col = 0; col < matrix[row].length; col++) {
        System.out.print(matrix[row][col] + " ");
    }
    System.out.println();
}
```

---

## 4. Working with Strings (*die Zeichenkettenverarbeitung*)

In Java, a `String` (**String (*die Zeichenkette*)**) is an object backed internally by an array of characters.

### String Immutability (*die Unveränderlichkeit von Zeichenketten*)
Strings in Java are **Immutable (*unveränderlich*)**: once a `String` object is created in memory, its characters can **never** be changed in place. Methods like `.toUpperCase()` or `.replace()` do not alter the original string—they return a **brand-new `String`**.

### Essential `String` Methods (*wichtige String-Methoden*)

| Method (*die Methode*) | Description & German Explanation | Example (`String s = "Java Kurs";`) | Result |
| :--- | :--- | :--- | :--- |
| `s.length()` | Length of the string (*die Zeichenkettenlänge*) *(Note the `()`!)* | `s.length()` | `9` |
| `s.charAt(index)` | Character at index (*das Zeichen am Index*) | `s.charAt(0)` | `'J'` |
| `s.equals(other)` | Exact content comparison (*der Inhaltsvergleich*) | `s.equals("Java Kurs")` | `true` |
| `s.equalsIgnoreCase(o)` | Case-insensitive comparison (*Vergleich ohne Groß-/Kleinschreibung*) | `s.equalsIgnoreCase("java kurs")` | `true` |
| `s.toLowerCase()` / `toUpperCase()` | Lowercase / Uppercase (*Klein- / Großbuchstaben*) | `s.toUpperCase()` | `"JAVA KURS"` |
| `s.substring(start, end)` | Extracts a **Substring (*die Teilzeichenkette*)** (`end` is exclusive) | `s.substring(0, 4)` | `"Java"` |
| `s.contains(sub)` | Checks if substring exists (*enthält Teilzeichenkette*) | `s.contains("Kurs")` | `true` |
| `s.split(delimiter)` | Splits string into a `String[]` array (*aufteilen*) | `s.split(" ")` | `{"Java", "Kurs"}` |
| `s.toCharArray()` | Converts string into a `char[]` array (*in Zeichen-Array umwandeln*) | `s.toCharArray()` | `{'J','a',...}` |

> [!TIP]
> **`array.length` vs. `string.length()`**
> * For an **Array (*das Array*)**, `.length` is a **Property (*die Eigenschaft*)** without parentheses: `numbers.length`.
> * For a **String (*die Zeichenkette*)**, `.length()` is a **Method (*die Methode*)** with parentheses: `text.length()`.

---

# 🛠️ Milestone 4 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in `src/main/java/milestone04`.

---

### ✏️ Exercise 1: Array Statistics & Reversal (*Array-Statistik & Umkehrung*)
Create `src/main/java/milestone04/ArrayAnalyzer.java` with a `main` method that:
1. Initializes an integer array: `int[] values = { 42, 15, 8, 99, 23, 4, 67, 12 };`.
2. Uses a loop to find and print:
   * The **Minimum (*das Minimum*)** value (`4`)
   * The **Maximum (*das Maximum*)** value (`99`)
   * The **Sum (*die Summe*)** and **Average (*der Durchschnitt*)** as a `double`.
3. Reverses the array **in place** (swapping elements from the front and back so the array becomes `{ 12, 67, 4, 23, 99, 8, 15, 42 }`) and prints the reversed array using an **Enhanced `for-each` Loop (*die Erweiterte For-Schleife*)**.

---

### ✏️ Exercise 2: Palindrome & Vowel Counter (*Palindrom-Prüfer & Vokalzähler*)
Create `src/main/java/milestone04/StringInspector.java` with a `main` method that:
1. Reads a word or phrase from the user via `Scanner` (e.g., `"Reliefpfeiler"` or `"Otto"`).
2. Counts how many **Vowels (*die Vokale*: `a, e, i, o, u`)** the input contains (case-insensitively).
3. Checks whether the word is a **Palindrome (*das Palindrom*)**—a word that reads the same forwards and backwards when ignoring uppercase/lowercase—and prints the result.

---

### 🏆 Mini-Project 4: Classroom Gradebook & Matrix Seating Chart (*das digitale Klassenbuch*)
Create `src/main/java/milestone04/GradebookApp.java` that combines 1D arrays, 2D arrays, loops, and strings:
1. Ask the teacher how many students are in the class (`int count`).
2. Create two parallel arrays of length `count`:
   * `String[] studentNames = new String[count];`
   * `double[] studentScores = new double[count];`
3. Use a `for` loop to read each student's name and exam score (`0.0` to `100.0`).
4. Print a formatted class report showing:
   * Every student's index, name (in uppercase), score, and whether they passed (`>= 50.0`).
   * The name and score of the **Top Student (*der Jahrgangsbeste*)**.
   * The overall **Class Average (*der Klassendurchschnitt*)**.
5. Bonus 2D Matrix: Create a `String[][] seatingChart = new String[2][3];` (2 rows, 3 seats per row), fill it with the first students from `studentNames` (or `"[Empty]"` if fewer than 6 students), and print the 2D seating chart grid.
