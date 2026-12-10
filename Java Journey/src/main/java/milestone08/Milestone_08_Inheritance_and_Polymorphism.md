# 🚀 Milestone 8: Inheritance (*die Vererbung*), `super` (*das Schlüsselwort `super`*), Method Overriding (*das Überschreiben*) & Polymorphism (*die Polymorphie*)

> **Phase 2: Object-Oriented Programming (*die Objektorientierte Programmierung — OOP*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md) | Previous: [Milestone 7](../milestone07/Milestone_07_Encapsulation_AccessModifiers_and_Static.md) | Next: [Milestone 9](../milestone09/Milestone_09_Abstraction_Interfaces_Enums_and_Records.md)

---

## 🇩🇪 Milestone 8 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Inheritance | *die Vererbung* (`extends`) |
| Superclass / Base Class / Parent Class | *die Oberklasse / die Basisklasse / die Elternklasse* |
| Subclass / Derived Class / Child Class | *die Unterklasse / die abgeleitete Klasse / die Kindklasse* |
| "Is-A" Relationship | *die „Ist-ein“-Beziehung (Vererbungsbeziehung)* |
| The `super` Keyword | *das Schlüsselwort `super` (Referenz auf die Oberklasse)* |
| Super Constructor Call | *der Konstruktoraufruf der Oberklasse* (`super(...)`) |
| Method Overriding | *das Überschreiben von Methoden* (`@Override`) |
| Annotation | *die Annotation / die Metadaten-Markierung* (`@Override`) |
| Polymorphism | *die Polymorphie / die Vielgestaltigkeit* |
| Dynamic Binding / Late Binding | *die Dynamische Bindung / Späte Bindung (zur Laufzeit)* |
| Upcasting | *das Upcasting (Implizite Typumwandlung nach oben)* |
| Downcasting | *das Downcasting (Explizite Typumwandlung nach unten)* |
| `instanceof` Operator (Pattern Matching) | *der Typprüfungsoperator* (`instanceof`) |
| Cosmic Superclass (`java.lang.Object`) | *die Wurzelklasse `Object`* (`toString()`, `equals()`, `hashCode()`) |
| `final` Class / `final` Method | *nicht vererbbare Klasse / nicht überschreibbare Methode* |

---

## 1. What is Inheritance? (*Was ist Vererbung?*)

Suppose you are building a university system with `Student` (*der Student*), `Professor` (*der Professor*), and `StaffMember` (*der Mitarbeiter*). All three share common attributes (`name`, `email`) and methods. Instead of duplicating code across all three classes, we extract their shared features into a **Superclass (*die Oberklasse / Basisklasse*)** called `Person`, and let the specialized **Subclasses (*die Unterklassen*)** inherit from it using the `extends` **Keyword (*das Schlüsselwort `extends`*)**.

### The "Is-A" Relationship (*die „Ist-ein“-Beziehung*)
Inheritance models an **"Is-A" Relationship (*die „Ist-ein“-Beziehung*)**:
* A `Car` **is a** `Vehicle` (*Ein Auto **ist ein** Fahrzeug*).
* A `Dog` **is an** `Animal` (*Ein Hund **ist ein** Tier*).
* A `SavingsAccount` **is a** `BankAccount` (*Ein Sparkonto **ist ein** Bankkonto*).

```mermaid
classDiagram
    class Vehicle {
        #String brand
        #int maxSpeed
        +describe()
    }
    class Car {
        -int numberOfDoors
        +describe()
    }
    class ElectricCar {
        -double batteryCapacityKWh
        +describe()
    }
    Vehicle <|-- Car : extends
    Car <|-- ElectricCar : extends
```

> [!NOTE]
> **Single Inheritance (*die Einfachvererbung*)**: In Java, a class can directly extend **only one** superclass (`class Car extends Vehicle`). However, inheritance can form a multi-level hierarchy (`ElectricCar extends Car`, which `extends Vehicle`).

---

## 2. Creating a Subclass (*eine Unterklasse erstellen*) & The `super` Keyword (*das Schlüsselwort `super`*)

When a **Subclass (*die Unterklasse*)** extends a **Superclass (*die Oberklasse*)**:
1. It inherits all `public` and `protected` attributes and methods of the superclass.
2. Its constructor **must** call the superclass constructor first using `super(...)` (**Super Constructor Call (*der Konstruktoraufruf der Oberklasse*)**)!

```java
package milestone08;

// Superclass (die Oberklasse)
public class Vehicle {
    protected String brand; // 'protected' (geschützt): accessible in subclasses!
    protected int maxSpeed;

    public Vehicle(String brand, int maxSpeed) {
        this.brand = brand;
        this.maxSpeed = maxSpeed;
    }

    public void move() {
        System.out.println(brand + " moves at up to " + maxSpeed + " km/h.");
    }
}
```

```java
package milestone08;

// Subclass (die Unterklasse) using 'extends'
public class ElectricCar extends Vehicle {
    private int batteryRangeKm;

    public ElectricCar(String brand, int maxSpeed, int batteryRangeKm) {
        // MUST be the very first statement in the constructor!
        super(brand, maxSpeed); // Calls Vehicle(String, int)
        this.batteryRangeKm = batteryRangeKm;
    }

    public int getBatteryRangeKm() {
        return this.batteryRangeKm;
    }
}
```

---

## 3. Method Overriding (*das Überschreiben von Methoden*)

What if a subclass needs a more specific implementation of an inherited method? It can **Override (*überschreiben*)** the method by defining a method with the **exact same Method Signature (*die Methodensignatur*)** and adding the `@Override` **Annotation (*die Annotation*)**:

```java
@Override // Tells the compiler: "Check that I am properly overriding a superclass method!"
public void move() {
    // Optional: call the superclass version first with super.move()
    System.out.println(brand + " glides silently on electric power (Range: " + batteryRangeKm + " km)!");
}
```

> [!TIP]
> **Method Overloading (*die Methodenüberladung*) vs. Method Overriding (*das Überschreiben von Methoden*)**:
> * **Overloading (*Überladen*)**: Same method name, **different parameters**, inside the same class (Milestone 5).
> * **Overriding (*Überschreiben*)**: Same method name, **exact same parameters & return type**, in a **Subclass (*die Unterklasse*)** replacing the behavior of the **Superclass (*die Oberklasse*)**.

---

## 4. Polymorphism (*die Polymorphie / Vielgestaltigkeit*) & Dynamic Binding (*die Dynamische Bindung*)

Because an `ElectricCar` **is a** `Vehicle`, a reference variable of type `Vehicle` can point to an object of any subclass of `Vehicle`! This is called **Upcasting (*das Upcasting*)**:

```java
Vehicle v1 = new Vehicle("Generic Bike", 25);
Vehicle v2 = new ElectricCar("Porsche Taycan", 260, 480); // Upcasting!
```

Now watch what happens when we store different subclasses inside a single `Vehicle[]` array and call `.move()` on each element:

```java
Vehicle[] fleet = { v1, v2 };

for (Vehicle v : fleet) {
    v.move(); // Dynamic Binding (die Dynamische Bindung)!
}
```
Even though the loop variable `v` has the declared type `Vehicle`, Java checks at **Runtime (*zur Laufzeit*)** what actual object `v` points to in memory (`ElectricCar`) and automatically executes `ElectricCar`'s overridden `move()` method! This runtime magic is called **Polymorphism (*die Polymorphie*)** via **Dynamic Binding (*die Dynamische Bindung*)**.

### Type Checking with `instanceof` (*Typprüfung mit `instanceof`*)
If you have a `Vehicle v` reference and want to call a method that *only* exists on `ElectricCar` (like `getBatteryRangeKm()`), use Java's modern **Pattern Matching `instanceof` (*Typprüfung mit Musterabgleich*)**:

```java
if (v instanceof ElectricCar electric) {
    // 'electric' is safely downcasted to ElectricCar!
    System.out.println("Battery range: " + electric.getBatteryRangeKm() + " km");
}
```

---

## 5. The Root Class `Object` (*die Wurzelklasse `Object`*) & `toString()`

In Java, **every** class implicitly extends `java.lang.Object`. That means every class inherits `public String toString()`. By overriding `toString()`, you can pass your object directly to `System.out.println(myObject)` and get a human-readable string instead of a cryptic memory hash like `Vehicle@6d06d69c`!

```java
@Override
public String toString() {
    return "ElectricCar[brand=" + brand + ", maxSpeed=" + maxSpeed + ", range=" + batteryRangeKm + "km]";
}
```

---

# 🛠️ Milestone 8 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in `src/main/java/milestone08`.

---

### ✏️ Exercise 1: Animal Kingdom & Polymorphic Sound (*Tierstimmen mit Polymorphie*)
Create `src/main/java/milestone08/AnimalHierarchyDemo.java` (or separate class files in `milestone08`):
1. Superclass **`Animal`**:
   * `protected String name;`
   * Constructor `public Animal(String name)`
   * Method `public void makeSound()` that prints `name + " makes a generic animal sound."`
   * Override `public String toString()` to return `"Animal: " + name`.
2. Subclasses **`Dog extends Animal`** and **`Cat extends Animal`**:
   * Both call `super(name)` in their constructors.
   * `Dog` overrides `makeSound()` with `@Override` to print `name + " barks: Wuff! Wuff!"` and adds a dog-only method `public void fetchBall()`.
   * `Cat` overrides `makeSound()` with `@Override` to print `name + " meows: Miau!"`.
3. In `main`, create an `Animal[] animals` array containing both `Dog` and `Cat` instances. Loop through the array calling `makeSound()`, and use `if (animal instanceof Dog dog)` to call `dog.fetchBall()`.

---

### ✏️ Exercise 2: Bank Account Inheritance (`SavingsAccount` & `CheckingAccount`) (*Kontovererbung*)
Create a bank account hierarchy in `src/main/java/milestone08`:
1. Superclass **`Account`**:
   * `protected String iban;` and `protected double balance;`
   * Constructor, `deposit(double amount)`, `public boolean withdraw(double amount)` (only allows withdrawal if `amount <= balance`), and `@Override public String toString()`.
2. Subclass **`CheckingAccount extends Account`** (*das Girokonto*):
   * Adds `private double overdraftLimit;` (*der Dispokreditrahmen*, e.g., `500.0`).
   * Overrides `withdraw(double amount)` so the user can withdraw up to `balance + overdraftLimit` (allowing `balance` to go negative down to `-overdraftLimit`).
3. Test both account types in `main`.

---

### 🏆 Mini-Project 8: Company Payroll & Polymorphic Bonus System (*das Gehaltsabrechnungssystem*)
Create a polymorphic payroll application in `src/main/java/milestone08`:
1. Superclass **`StaffMember`**:
   * `protected String name;`, `protected int id;`, `protected double baseSalary;`
   * Constructor initializing all three.
   * Method `public double calculateMonthlyPay()` returning `baseSalary`.
   * `@Override public String toString()` returning formatted employee details and monthly pay.
2. Subclass **`Manager extends StaffMember`**:
   * Adds `private double teamBonus;`.
   * Overrides `calculateMonthlyPay()` to return `super.calculateMonthlyPay() + teamBonus`.
3. Subclass **`Developer extends StaffMember`**:
   * Adds `private String programmingLanguage;` and `private int overtimeHours;`.
   * Overrides `calculateMonthlyPay()` to return `super.calculateMonthlyPay() + (overtimeHours * 45.0)`.
4. In **`PayrollApp.java`**, create a `StaffMember[] team` array containing a mix of `StaffMember`, `Manager`, and `Developer` objects. Loop through the array, print each employee (`System.out.println(member)`), and calculate the total monthly payroll for the entire company!
