# 🚀 Milestone 6: Classes (*die Klassen*), Objects (*die Objekte*), Attributes (*die Attribute*) & Constructors (*die Konstruktoren*)

> **Phase 2: Object-Oriented Programming (*die Objektorientierte Programmierung — OOP*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md) | Previous: [Milestone 5](../milestone05/Milestone_05_Methods_Scope_and_Overloading.md) | Next: [Milestone 7](../milestone07/Milestone_07_Encapsulation_AccessModifiers_and_Static.md)

---

## 🇩🇪 Milestone 6 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Object-Oriented Programming (OOP) | *die Objektorientierte Programmierung (OOP)* |
| Class (Blueprint) | *die Klasse (der Bauplan)* |
| Object / Instance | *das Objekt / die Instanz (das Exemplar)* |
| Instantiation (creating an object) | *die Instanziierung / die Objekterzeugung* (`new`) |
| Attribute / Field / Instance Variable | *das Attribut / das Datenfeld / die Instanzvariable* |
| Instance Method (Behavior) | *die Instanzmethode (das Verhalten)* |
| State of an Object | *der Zustand eines Objekts* |
| Constructor | *der Konstruktor* |
| Default Constructor (No-Arg Constructor) | *der Standardkonstruktor (parameterloser Konstruktor)* |
| Parameterized Constructor | *der parametrisierte Konstruktor* |
| Constructor Overloading | *die Konstruktorüberladung* |
| Constructor Chaining | *die Konstruktorverkettung* (`this(...)`) |
| The `this` Reference | *die `this`-Referenz (Selbstreferenz)* |
| Shadowing (Name Shadowing) | *die Verschattung (von Variablennamen)* |
| Reference Variable | *die Referenzvariable* |
| `null` Reference | *die Nullreferenz* (`null`) |
| Garbage Collection | *die Automatische Speicherbereinigung* (*Garbage Collection*) |

---

## 1. From Procedural to Object-Oriented Programming (*Von der prozeduralen zur objektorientierten Programmierung*)

In **Phase 1**, data (variables/arrays) and behavior (static methods) lived separately. In real-world software, we model concepts from the real world—such as a `BankAccount` (*das Bankkonto*), a `Car` (*das Auto*), or a `Student` (*der Student*)—by bundling **State (*der Zustand*)** and **Behavior (*das Verhalten*)** together into a single unit.

### Class (*die Klasse*) vs. Object (*das Objekt / die Instanz*)

* **Class (*die Klasse*)**: The **Blueprint (*der Bauplan*)** or template. It defines *what attributes* and *what methods* objects of this type will have. A class itself is just a plan—like an architect's blueprint for a house.
* **Object / Instance (*das Objekt / die Instanz*)**: A concrete realization created in memory (**Heap (*der Heap-Speicher*)**) from the class blueprint using the `new` **Keyword (*das Schlüsselwort*)**. From one `Car` class blueprint, you can build thousands of independent `Car` objects!

```mermaid
classDiagram
    class Car {
        +String brand
        +String color
        +int currentSpeed
        +accelerate(int amount)
        +brake()
    }
```

---

## 2. Defining a Class: Attributes (*die Attribute*) & Instance Methods (*die Instanzmethoden*)

* **Attributes / Fields (*die Attribute / Instanzvariablen*)**: Variables declared directly inside the class (outside any method). Every object gets its own separate copy of these attributes!
* **Instance Methods (*die Instanzmethoden*)**: Methods declared **without** the `static` keyword. They operate directly on a specific object's attributes.

```java
package milestone06;

// Class Blueprint (der Klassen-Bauplan)
public class Car {
    // 1. Attributes / Instance Variables (die Attribute / Instanzvariablen)
    String brand;
    String model;
    int speed;

    // 2. Instance Methods (die Instanzmethoden) - Notice: NO 'static' keyword!
    public void accelerate(int increment) {
        speed += increment;
        System.out.println(brand + " " + model + " accelerates to " + speed + " km/h.");
    }

    public void brake() {
        speed = 0;
        System.out.println(brand + " " + model + " stopped.");
    }
}
```

---

## 3. Constructors (*die Konstruktoren*) & The `this` Keyword (*das Schlüsselwort `this`*)

How do we initialize an object's attributes when we create it with `new`? With a **Constructor (*der Konstruktor*)**!

### Rules of a Constructor (*Regeln für Konstruktoren*):
1. Its name **must match the Class name 100%**.
2. It has **no Return Type (*kein Rückgabetyp*)**—not even `void`!
3. It is called automatically whenever you write `new ClassName(...)`.

### The `this` Reference (*die `this`-Referenz*)
Inside a constructor or instance method, `this` refers to **the current object itself (*das aktuelle Objekt selbst*)**. When a parameter has the same name as an attribute (**Shadowing (*die Verschattung*)**), `this.brand` refers to the object's attribute, while `brand` refers to the parameter:

```java
package milestone06;

public class Book {
    String title;
    String author;
    double price;

    // 1. No-Arg / Default Constructor (der Standardkonstruktor)
    public Book() {
        // Constructor Chaining (die Konstruktorverkettung): calls the 3-arg constructor!
        this("Unknown Title", "Unknown Author", 0.0);
    }

    // 2. Parameterized Constructor (der parametrisierte Konstruktor)
    public Book(String title, String author, double price) {
        this.title = title;   // 'this.title' is the Attribute; 'title' is the Parameter
        this.author = author;
        this.price = price;
    }

    public void printInfo() {
        System.out.printf("'%s' by %s (%.2f EUR)%n", this.title, this.author, this.price);
    }
}
```

### Creating & Using Objects (*Objekte erzeugen und verwenden — die Instanziierung*)

```java
public class BookStoreMain {
    public static void main(String[] args) {
        // Instantiation (die Instanziierung) using 'new'
        Book book1 = new Book("Clean Code", "Robert C. Martin", 39.99);
        Book book2 = new Book("Effective Java", "Joshua Bloch", 45.00);
        Book book3 = new Book(); // Calls the no-arg constructor

        // Calling Instance Methods using the Dot Operator (der Punktoperator '.')
        book1.printInfo();
        book2.printInfo();
        book3.printInfo();
    }
}
```

> [!WARNING]
> **Default Constructor Rule (*die Standardkonstruktor-Regel*)**:
> If you write **no constructor at all**, the Java compiler automatically generates an empty no-argument **Default Constructor (*der Standardkonstruktor*)** `public Book() {}`.
> However, as soon as you write **any** parameterized constructor, Java **stops** generating the free no-arg constructor!

---

## 4. Object References (*die Objektreferenzen*) & `null` (*die Nullreferenz*)

A variable of a class type (like `Book book1`) does **not** hold the object itself—it holds a **Reference (*die Referenz / Speicheradresse*)** pointing to the object on the **Heap (*der Heap-Speicher*)**.
* If a reference variable does not point to any object yet, its value is **`null` (*die Nullreferenz*)**.
* Calling a method or accessing an attribute on a `null` reference causes the famous **`NullPointerException` (*der Nullzeigerfehler*)** at runtime!

---

# 🛠️ Milestone 6 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in `src/main/java/milestone06`.

---

### ✏️ Exercise 1: The `Rectangle` Blueprint (*die Rechteck-Klasse*)
Create `src/main/java/milestone06/Rectangle.java` and test it in `main`:
1. Define two attributes (**Attributes (*die Attribute*)**): `double width` and `double height`.
2. Write **Overloaded Constructors (*überladene Konstruktoren*)**:
   * `public Rectangle(double width, double height)` (initializes both using `this`).
   * `public Rectangle(double side)` (creates a square by calling `this(side, side)` — **Constructor Chaining (*die Konstruktorverkettung*)**).
3. Write three **Instance Methods (*die Instanzmethoden*)**:
   * `public double getArea()` ($\text{width} \times \text{height}$)
   * `public double getPerimeter()` ($2 \times (\text{width} + \text{height})$)
   * `public boolean isSquare()` (returns `true` if `width == height`)
4. In `main`, instantiate two `Rectangle` objects (one rectangle, one square) and print their area, perimeter, and `isSquare()` status.

---

### ✏️ Exercise 2: Smartphone Battery & Storage Model (*das Smartphone-Objektmodell*)
Create `src/main/java/milestone06/Smartphone.java`:
1. Attributes: `String brand`, `String model`, `int batteryLevel` (`0` to `100`), `double freeStorageGB`.
2. Constructor: `public Smartphone(String brand, String model, double freeStorageGB)` that initializes `batteryLevel` to `100`.
3. Instance Methods:
   * `public void usePhone(int minutes)`: Reduces `batteryLevel` by `minutes / 2` (minimum `0`).
   * `public void chargePhone(int amount)`: Increases `batteryLevel` by `amount` (maximum `100`).
   * `public boolean installApp(String appName, double appSizeGB)`: Checks if `freeStorageGB >= appSizeGB` and `batteryLevel > 5`. If yes, subtracts `appSizeGB` from `freeStorageGB` and returns `true`; otherwise prints an error and returns `false`.
   * `public void printStatus()`: Prints brand, model, battery %, and remaining storage.
4. Create a `main` method that instantiates a `Smartphone` and tests all four methods.

---

### 🏆 Mini-Project 6: Coffee Shop Order & Product System (*das Café-Bestellsystem*)
Create two classes inside `src/main/java/milestone06`:
1. **`CoffeeOrder.java`**:
   * Attributes: `String customerName`, `String drinkName`, `char size` (`'S'`, `'M'`, `'L'`), `double basePrice`, `boolean withOatMilk`.
   * Overloaded Constructors:
     * Full constructor initializing all 5 attributes.
     * Short constructor taking only `(String customerName, String drinkName)` that defaults to size `'M'`, `basePrice = 3.50`, and `withOatMilk = false`.
   * Instance method `public double calculateFinalPrice()`:
     * Size `'S'` subtracts `0.50 EUR`; Size `'L'` adds `0.80 EUR`.
     * If `withOatMilk` is `true`, add `0.60 EUR`.
   * Instance method `public void printReceipt()`: Prints a formatted receipt line for this order.
2. **`CoffeeShopApp.java`**:
   * In `main`, create an **Array of Objects (*das Objekt-Array*)** `CoffeeOrder[] orders = new CoffeeOrder[3];`.
   * Populate the array with 3 different `CoffeeOrder` instances, loop through the array using a `for-each` loop, print each receipt, and calculate the shop's total revenue!
