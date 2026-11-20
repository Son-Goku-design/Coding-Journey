# 🚀 Milestone 9: Abstraction (*die Abstraktion*), Interfaces (*die Schnittstellen*), Enums (*die Aufzählungstypen*) & Records (*die Datensatzklassen*)

> **Phase 2: Object-Oriented Programming (*die Objektorientierte Programmierung — OOP*)**
> Back to [00_Java_Journey_Roadmap.md](../../../../00_Java_Journey_Roadmap.md) | Previous: [Milestone 8](../milestone08/Milestone_08_Inheritance_and_Polymorphism.md)

---

## 🇩🇪 Milestone 9 Vocabulary Reference (*das Fachwörterbuch*)

| English Term | German Technical Term (*deutscher Fachbegriff*) |
| :--- | :--- |
| Abstraction | *die Abstraktion* |
| Abstract Class | *die Abstrakte Klasse* (`abstract class`) |
| Concrete Class | *die Konkrete Klasse (instanziierbare Klasse)* |
| Abstract Method | *die Abstrakte Methode (ohne Methodenrumpf)* |
| Interface | *die Schnittstelle / das Interface* (`interface`) |
| Implementing an Interface | *das Implementieren einer Schnittstelle* (`implements`) |
| Contract (Interface Contract) | *der Vertrag / die Schnittstellenvereinbarung* |
| Default Method (in Interface) | *die Standardmethode (in einer Schnittstelle)* (`default`) |
| Multiple Interface Implementation | *die Mehrfachimplementierung von Schnittstellen* |
| Composition ("Has-A" Relationship) | *die Komposition („Hat-ein“-Beziehung)* |
| Enumeration (`enum`) | *der Aufzählungstyp / die Enumeration* (`enum`) |
| Record (`record`) | *die Datensatzklasse / das Record* (`record`) |
| Immutable Data Carrier | *der unveränderliche Datenträger* |

---

## 1. Abstract Classes (*die Abstrakten Klassen*) & Abstract Methods (*die Abstrakten Methoden*)

Think about a geometric `Shape` (*die Geometrische Form*). Every `Circle` (*der Kreis*) and `Rectangle` (*das Rechteck*) is a `Shape` and has an area (`calculateArea()`).
However:
1. Does a generic, formless `new Shape()` object make sense on its own? **No!**
2. Is there a single formula for `calculateArea()` inside `Shape` before we know whether it's a circle or a rectangle? **No!**

To model this in Java, we declare `Shape` as an **Abstract Class (*die Abstrakte Klasse*)** using the `abstract` **Keyword (*das Schlüsselwort `abstract`*)**:

```java
package milestone09;

// Abstract Class (die Abstrakte Klasse) - CANNOT be instantiated with 'new Shape()'!
public abstract class Shape {
    protected String color;

    public Shape(String color) {
        this.color = color;
    }

    // Concrete Method (die konkrete Methode) - shared by all subclasses
    public String getColor() {
        return this.color;
    }

    // Abstract Method (die Abstrakte Methode) - NO method body { }, ends with semicolon!
    public abstract double calculateArea();
}
```

### Rules of Abstract Classes (*Regeln für Abstrakte Klassen*):
1. You **cannot** instantiate an abstract class directly (`new Shape("Red")` causes a compiler error!).
2. An abstract class **can** have attributes, constructors (called by subclasses via `super(...)`), and normal **Concrete Methods (*die konkreten Methoden*)**.
3. Any **Concrete Subclass (*die konkrete Unterklasse*)** that extends `Shape` **must** override and implement all **Abstract Methods (*die abstrakten Methoden*)**:

```java
package milestone09;

public class Circle extends Shape {
    private double radius;

    public Circle(String color, double radius) {
        super(color);
        this.radius = radius;
    }

    @Override
    public double calculateArea() {
        return Math.PI * radius * radius;
    }
}
```

---

## 2. Interfaces (*die Schnittstellen*)

While an **Abstract Class (*die Abstrakte Klasse*)** defines **"what an object IS"** (*"Is-A" relationship*), an **Interface (*die Schnittstelle*)** defines a **Contract (*der Vertrag*)** of **"what an object CAN DO"** (capabilities, often named with `-able`, like `Payable`, `Comparable`, `Flyable`).

Furthermore, while a Java class can only `extends` **one** superclass, a class can `implements` **as many Interfaces as it wants** (**Multiple Interface Implementation (*die Mehrfachimplementierung von Schnittstellen*)**)!

```java
package milestone09;

// Interface (die Schnittstelle)
public interface Payable {
    // Implicitly 'public abstract' (öffentlich und abstrakt)
    boolean processPayment(double amount);

    String getPaymentReceipt();

    // Default Method (die Standardmethode) - optional to override!
    default void printSecurityNotice() {
        System.out.println("256-Bit SSL Encrypted Transaction (Verschlüsselte Transaktion).");
    }
}
```

### Implementing an Interface (*eine Schnittstelle implementieren*)
A class signs the interface contract using the `implements` keyword and must implement every abstract method of the interface:

```java
package milestone09;

public class CreditCardPayment implements Payable {
    private String cardHolder;
    private String maskedCardNumber;

    public CreditCardPayment(String cardHolder, String maskedCardNumber) {
        this.cardHolder = cardHolder;
        this.maskedCardNumber = maskedCardNumber;
    }

    @Override
    public boolean processPayment(double amount) {
        System.out.printf("Charging %.2f EUR to credit card %s (%s)%n",
                amount, maskedCardNumber, cardHolder);
        return true;
    }

    @Override
    public String getPaymentReceipt() {
        return "CreditCard Receipt for " + cardHolder;
    }
}
```

### Abstract Class (*Abstrakte Klasse*) vs. Interface (*Schnittstelle*)

| Feature (*Merkmal*) | Abstract Class (`abstract class`) | Interface (`interface`) |
| :--- | :--- | :--- |
| **Keyword to use** | `extends` | `implements` |
| **How many per class?** | Only **1** superclass | **Unlimited** interfaces (`implements A, B, C`) |
| **Instance Attributes** | ✅ Yes (`protected`, `private` fields) | ❌ No (only `public static final` constants) |
| **Constructors** | ✅ Yes (called via `super(...)`) | ❌ No |
| **Relationship** | Shared identity (*"Is-A"*) | Shared capability / contract (*"Can-Do"*) |

---

## 3. Enumerations (`enum` — *der Aufzählungstyp*)

When a variable can only take one of a fixed set of predefined constants—such as days of the week, order statuses (`PENDING`, `SHIPPED`, `DELIVERED`, `CANCELLED`), or payment types—using raw integers or strings is error-prone. Instead, use an **Enumeration (`enum` — *der Aufzählungstyp*)**:

```java
package milestone09;

public enum OrderStatus {
    PENDING("In Bearbeitung"),
    SHIPPED("Versandt"),
    DELIVERED("Zugestellt"),
    CANCELLED("Storniert");

    private final String germanLabel;

    // Enum Constructor (der Enum-Konstruktor)
    OrderStatus(String germanLabel) {
        this.germanLabel = germanLabel;
    }

    public String getGermanLabel() {
        return this.germanLabel;
    }
}
```

Usage:
```java
OrderStatus status = OrderStatus.SHIPPED;
System.out.println(status + " -> " + status.getGermanLabel()); // SHIPPED -> Versandt
```

---

## 4. Modern Java Records (`record` — *die Datensatzklasse*)

Often, you need a class whose sole purpose is to hold immutable data (e.g., `Coordinates`, `CustomerDto`, `InvoiceItem`). Writing `private final` fields, a constructor, getters, `toString()`, `equals()`, and `hashCode()` by hand takes 50+ lines of boilerplate.

In modern Java (Java 16+), a **Record (*die Datensatzklasse*)** generates all of that in **one single line**:

```java
package milestone09;

// Automatically creates:
// - private final fields: name, price, quantity
// - Canonical constructor: InvoiceItem(String name, double price, int quantity)
// - Accessor methods: item.name(), item.price(), item.quantity()
// - Complete toString(), equals(), and hashCode() implementations!
public record InvoiceItem(String name, double price, int quantity) {

    // You can still add custom methods inside a record!
    public double totalLinePrice() {
        return price * quantity;
    }
}
```

---

# 🛠️ Milestone 9 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in ``.

---

### ✏️ Exercise 1: Abstract Geometric Shapes (`Shape`, `Circle`, `Rectangle`) (*Abstrakte Formen*)
Create a shape hierarchy in ``:
1. Create an **Abstract Class (*die Abstrakte Klasse*)** `Shape`:
   * Attribute: `protected String name;`
   * Constructor: `public Shape(String name)`
   * **Abstract Methods (*die Abstrakten Methoden*)**: `public abstract double getArea();` and `public abstract double getPerimeter();`
   * Concrete method: `public void printSummary()` that prints the shape's `name`, `getArea()`, and `getPerimeter()`.
2. Create two **Concrete Subclasses (*die konkreten Unterklassen*)**: `Circle extends Shape` and `Rectangle extends Shape` that implement `getArea()` and `getPerimeter()`.
3. Test them polymorphically inside a `Shape[]` array in `main`.

---

### ✏️ Exercise 2: Smart Home Interfaces & Enums (*Smart-Home-Schnittstellen & Aufzählungstypen*)
Create a Smart Home device control system in ``:
1. Create an `enum RoomType` (**Enumeration (*der Aufzählungstyp*)**) with values `LIVING_ROOM`, `BEDROOM`, `KITCHEN`, `OFFICE`.
2. Create two **Interfaces (*die Schnittstellen*)**:
   * `Switchable` with methods `void turnOn()`, `void turnOff()`, and `boolean isOn()`.
   * `Dimmable` with method `void setBrightness(int percent)`.
3. Create a class `SmartLamp implements Switchable, Dimmable` (**Multiple Interface Implementation (*die Mehrfachimplementierung*)**) with attributes `String deviceName`, `RoomType room`, `boolean on`, and `int brightness`, and test it in `main`.

---

### 🏆 Mini-Project 9: E-Commerce Checkout Engine (*das E-Commerce-Bezahlsystem*)
Combine **Abstract Classes (*Abstrakte Klassen*)**, **Interfaces (*Schnittstellen*)**, **Enums (*Aufzählungstypen*)**, and **Records (*Datensatzklassen*)** in ``:
1. **`Currency` (`enum`)**: Values `EUR("€")`, `USD("$")`, `GBP("£")` with a `symbol` attribute and getter.
2. **`CartItem` (`record`)**: `public record CartItem(String productName, double unitPrice, int quantity)` with an instance method `public double subtotal()`.
3. **`Refundable` (`interface`)**: Method `boolean refund(double amount);`.
4. **`PaymentMethod` (`abstract class`)**:
   * Attribute: `protected String accountIdentifier;` and `protected Currency currency;`
   * Abstract method: `public abstract boolean authorizeAndPay(double totalAmount);`
5. Create two concrete subclasses of `PaymentMethod`:
   * **`PayPalPayment extends PaymentMethod implements Refundable`**
   * **`BankTransferPayment extends PaymentMethod`**
6. In **`CheckoutApp.java`**, create an array of `CartItem` records, calculate the cart total, pay for the order polymorphically using a `PaymentMethod`, and check with `if (payment instanceof Refundable refundable)` whether a refund can be issued!
