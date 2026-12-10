# 🚀 Milestone 7: Encapsulation (*die Kapselung*), Access Modifiers (*die Zugriffsmodifikatoren*), Getters/Setters (*Getter & Setter*) & `static` (*Statische Elemente*)

> **Phase 2: Object-Oriented Programming (*die Objektorientierte Programmierung — OOP*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md) | Previous: [Milestone 6](../milestone06/Milestone_06_Classes_Objects_and_Constructors.md) | Next: [Milestone 8](../milestone08/Milestone_08_Inheritance_and_Polymorphism.md)

---

## 🇩🇪 Milestone 7 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Encapsulation | *die Kapselung / die Datenkapselung* |
| Information Hiding | *das Geheimnisprinzip (Information Hiding)* |
| Access Modifier / Visibility Modifier | *der Zugriffsmodifikator / die Sichtbarkeit* |
| `private` (Class-only visibility) | *privat (nur innerhalb derselben Klasse sichtbar)* |
| Package-Private (Default visibility) | *paketsichtbar (Standardsichtbarkeit ohne Schlüsselwort)* |
| `protected` (Package + Subclasses) | *geschützt (im Paket und in Unterklassen sichtbar)* |
| `public` (Everywhere visible) | *öffentlich (überall sichtbar)* |
| Getter Method (Accessor) | *die Getter-Methode / die Zugriffsmethode (lesend)* |
| Setter Method (Mutator) | *die Setter-Methode / die Änderungsmethode (schreibend)* |
| Data Invariant / Validation | *die Dateninvariante / die Gültigkeitsprüfung* |
| Static Keyword (`static`) | *das Schlüsselwort `static` (klassenbezogen)* |
| Class Variable (Static Field) | *die Klassenvariable / das statische Attribut* |
| Class Method (Static Method) | *die Klassenmethode / die statische Methode* |
| Package | *das Paket* (`package`) |
| Import Statement | *die Import-Anweisung* (`import`) |

---

## 1. The Problem with Unprotected Attributes (*Das Problem ungeschützter Attribute*)

In Milestone 6, anyone could directly modify an object's attributes from outside:
```java
BankAccount account = new BankAccount("DE123", 500.0);
account.balance = -999999.0; // Disaster! Invalid state!
```
Allowing external classes to reach directly into an object's internal data violates **Information Hiding (*das Geheimnisprinzip*)**.

---

## 2. Encapsulation (*die Datenkapselung*) & Access Modifiers (*die Zugriffsmodifikatoren*)

**Encapsulation (*die Datenkapselung*)** means hiding an object's internal **Attributes (*die Attribute*)** using `private` and only allowing controlled access through `public` **Methods (*die Methoden*)** (**Getters & Setters (*Getter- und Setter-Methoden*)**).

### The 4 Access Modifiers in Java (*die 4 Zugriffsmodifikatoren*)

| Modifier (*Modifikator*) | German Term | Same Class (*Gleiche Klasse*) | Same Package (*Gleiches Paket*) | Subclass (*Unterklasse*) | Everywhere (*Überall*) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`private`** | *privat* | ✅ | ❌ | ❌ | ❌ |
| *(none / default)* | *paketsichtbar* | ✅ | ✅ | ❌ | ❌ |
| **`protected`** | *geschützt* | ✅ | ✅ | ✅ | ❌ |
| **`public`** | *öffentlich* | ✅ | ✅ | ✅ | ✅ |

---

## 3. Getters (*die Getter-Methoden*) & Setters (*die Setter-Methoden*)

* **Getter (*die Getter-Methode*)**: Returns the value of a `private` attribute (`getAttributeName()`, or `isAttributeName()` for `boolean`).
* **Setter (*die Setter-Methode*)**: Validates a new value before updating a `private` attribute (`setAttributeName(...)`). If an attribute should never change after construction (like an account's `iban`), simply **do not provide a setter** (making it read-only)!

```java
package milestone07;

public class BankAccount {
    // 1. Private Attributes (private Attribute - Information Hiding)
    private final String iban;
    private String ownerName;
    private double balance;

    public BankAccount(String iban, String ownerName, double initialBalance) {
        this.iban = iban;
        this.ownerName = ownerName;
        setBalance(initialBalance); // Reuse validation in constructor!
    }

    // 2. Getters (Getter-Methoden)
    public String getIban() {
        return this.iban;
    }

    public String getOwnerName() {
        return this.ownerName;
    }

    public double getBalance() {
        return this.balance;
    }

    // 3. Setters with Validation (Setter-Methoden mit Validierung)
    public void setOwnerName(String ownerName) {
        if (ownerName != null && !ownerName.isBlank()) {
            this.ownerName = ownerName;
        }
    }

    private void setBalance(double balance) {
        if (balance >= 0) {
            this.balance = balance;
        } else {
            System.out.println("Error: Initial balance cannot be negative!");
            this.balance = 0.0;
        }
    }

    public void deposit(double amount) {
        if (amount > 0) {
            this.balance += amount;
        }
    }
}
```

---

## 4. Instance vs. `static` Class Members (*Instanz- vs. Klassenelemente mit `static`*)

What does the **`static` Keyword (*das Schlüsselwort `static`*)** actually mean?
* **Without `static` (Instance Member — *das Instanzelement*)**: Belongs to **each individual Object (*das Objekt*)**. Every `BankAccount` object has its own `balance`.
* **With `static` (Class Member — *das Klassenelement*)**: Belongs to the **Class itself (*die Klasse selbst*)**, shared across **all** objects of that class!

```java
package milestone07;

public class Employee {
    // Class Variable (die Klassenvariable) - shared by ALL Employee objects!
    private static int totalEmployees = 0;

    // Constant (die Klassenkonstante)
    public static final String COMPANY_NAME = "TechCorp GmbH";

    // Instance Variables (die Instanzvariablen) - unique per Employee object
    private final int employeeId;
    private String name;

    public Employee(String name) {
        totalEmployees++; // Increments the shared counter every time 'new Employee()' is called!
        this.employeeId = totalEmployees;
        this.name = name;
    }

    // Class Method (die Klassenmethode) - called on the class: Employee.getTotalEmployees()
    public static int getTotalEmployees() {
        return totalEmployees;
    }

    public int getEmployeeId() {
        return this.employeeId;
    }

    public String getName() {
        return this.name;
    }
}
```

> [!IMPORTANT]
> **Golden Rule of `static` (*die Grundregel für `static`*)**:
> A `static` method (like `main` or `Employee.getTotalEmployees()`) exists even if **zero objects** have been created. Therefore, a `static` method **cannot** use `this` and **cannot** directly access non-static instance attributes or instance methods!

---

# 🛠️ Milestone 7 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in `src/main/java/milestone07`.

---

### ✏️ Exercise 1: Encapsulated `Thermostat` (*Gekapseltes Thermostat*)
Create `src/main/java/milestone07/Thermostat.java`:
1. Declare `private` attributes: `private String roomName;` and `private double targetTemperature;`.
2. Declare two `public static final` constants (**Class Constants (*die Klassenkonstanten*)**): `MIN_TEMP = 15.0` and `MAX_TEMP = 30.0`.
3. In the constructor and in `public void setTargetTemperature(double temp)`, enforce the rule:
   * If `temp < MIN_TEMP`, set `targetTemperature = MIN_TEMP` and print a warning.
   * If `temp > MAX_TEMP`, set `targetTemperature = MAX_TEMP` and print a warning.
   * Otherwise, set `targetTemperature = temp`.
4. Provide getters `getRoomName()` and `getTargetTemperature()`. Test valid and out-of-range temperatures (`10.0`, `22.5`, `38.0`) in `main`.

---

### ✏️ Exercise 2: Auto-Incrementing `Ticket` Counter with `static` (*Statischer Ticketzähler*)
Create `src/main/java/milestone07/SupportTicket.java`:
1. Add a `private static int nextTicketNumber = 1000;` (**Class Variable (*die Klassenvariable*)**) and `private static int openTicketsCount = 0;`.
2. Add `private` instance attributes: `private final int ticketId;`, `private String issueDescription;`, and `private boolean resolved;`.
3. Every time a new `SupportTicket(String issueDescription)` is constructed:
   * Assign `this.ticketId = nextTicketNumber++;`
   * Increment `openTicketsCount++;`
   * Set `this.resolved = false;`
4. Write an instance method `public void resolveTicket()` that sets `resolved = true` and decrements `openTicketsCount--` (make sure calling `resolveTicket()` twice on the same ticket doesn't decrement `openTicketsCount` twice!).
5. Write a `public static int getOpenTicketsCount()` **Class Method (*die Klassenmethode*)** and test creating and resolving 3 tickets in `main`.

---

### 🏆 Mini-Project 7: Library Member & Book Lending System (*das Bibliotheks-Ausleihsystem*)
Create two encapsulated classes inside `src/main/java/milestone07`:
1. **`LibraryBook.java`**:
   * `private final String isbn;`
   * `private String title;`
   * `private boolean borrowed;`
   * `private static int totalAvailableBooks = 0;`
   * When a `LibraryBook` is created, it starts as `borrowed = false`, and `totalAvailableBooks` increases by `1`.
   * Provide `public boolean borrowBook()` (if not already borrowed, sets `borrowed = true`, decreases `totalAvailableBooks`, and returns `true`; otherwise returns `false`).
   * Provide `public boolean returnBook()` (if currently borrowed, sets `borrowed = false`, increases `totalAvailableBooks`, and returns `true`).
2. **`LibraryApp.java`**:
   * Create 3 `LibraryBook` objects, print `LibraryBook.getTotalAvailableBooks()`, test borrowing a book, attempting to borrow the same book a second time, and returning it.
