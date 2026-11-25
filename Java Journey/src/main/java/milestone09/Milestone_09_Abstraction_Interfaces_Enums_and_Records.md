# 🚀 Milestone 9: Abstraction (*die Abstraktion*), Interfaces (*die Schnittstellen*), Enums (*die Aufzählungstypen*), Records (*die Datensatzklassen*) & Extra Topic: Lambda Expressions (*die Lambda-Ausdrücke*)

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
| Static Interface Method | *die statische Schnittstellenmethode* (`static`) |
| Multiple Interface Implementation | *die Mehrfachimplementierung von Schnittstellen* |
| Composition ("Has-A" Relationship) | *die Komposition („Hat-ein“-Beziehung)* |
| Enumeration (`enum`) | *der Aufzählungstyp / die Enumeration* (`enum`) |
| Record (`record`) | *die Datensatzklasse / das Record* (`record`) |
| Compact Constructor | *der kompakte Konstruktor (im Record)* |
| Immutable Data Carrier | *der unveränderliche Datenträger* |
| Functional Interface | *die Funktionale Schnittstelle / das Functional Interface* (`@FunctionalInterface`) |
| Single Abstract Method (SAM) | *die einzelne abstrakte Methode* |
| Anonymous Inner Class | *die anonyme innere Klasse* |
| Lambda Expression | *der Lambda-Ausdruck* (`->`) |
| Arrow Operator | *der Pfeiloperator* (`->`) |
| Parameter List & Lambda Body | *die Parameterliste und der Lambda-Rumpf* |
| Method Reference | *die Methodenreferenz* (`::`) |
| Effectively Final Variable | *die effektiv finale Variable* |

---

## 1. Abstract Classes (*die Abstrakten Klassen*) & Abstract Methods (*die Abstrakten Methoden*)

Think about a geometric `Shape` (*die Geometrische Form*). Every `Circle` (*der Kreis*) and `Rectangle` (*das Rechteck*) is a `Shape` and has an area (`calculateArea()`).
However:
1. Does a generic, formless `new Shape()` object make sense on its own? **No!**
2. Is there a single formula for `calculateArea()` inside `Shape` before we know whether it's a circle or a rectangle? **No!**

To model this in Java, we declare `Shape` as an **Abstract Class (*die Abstrakte Klasse*)** using the `abstract` **Keyword (*das Schlüsselwort `abstract`*)**:

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        #String color
        +getColor() String
        +calculateArea()* double
    }
    class Circle {
        -double radius
        +calculateArea() double
    }
    class Rectangle {
        -double width
        -double height
        +calculateArea() double
    }
    Shape <|-- Circle : extends
    Shape <|-- Rectangle : extends
```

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

### Rules of Abstract Classes (*Regeln für Abstrakte Klassen*)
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
    // Implicitly 'public static final' constant (Klassenkonstante)
    double MAX_TRANSACTION_EUR = 10_000.00;

    // Implicitly 'public abstract' (öffentlich und abstrakt)
    boolean processPayment(double amount);

    String getPaymentReceipt();

    // Default Method (die Standardmethode) - optional to override!
    default void printSecurityNotice() {
        System.out.println("256-Bit SSL Encrypted Transaction (Verschlüsselte Transaktion).");
    }

    // Static Interface Method (statische Schnittstellenmethode) - called via Payable.isValidAmount(...)
    static boolean isValidAmount(double amount) {
        return amount > 0 && amount <= MAX_TRANSACTION_EUR;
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
        if (!Payable.isValidAmount(amount)) {
            System.out.println("Invalid payment amount!");
            return false;
        }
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
| **Methods** | Concrete & `abstract` methods | `abstract`, `default`, `static` (and `private` helper) methods |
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

    // Enum Constructor (der Enum-Konstruktor) - always implicitly private!
    OrderStatus(String germanLabel) {
        this.germanLabel = germanLabel;
    }

    public String getGermanLabel() {
        return this.germanLabel;
    }
}
```

Usage (including `values()` and `switch`):
```java
OrderStatus status = OrderStatus.SHIPPED;
System.out.println(status + " -> " + status.getGermanLabel()); // SHIPPED -> Versandt

// Iterate over all enum constants using values()
for (OrderStatus s : OrderStatus.values()) {
    System.out.println(s.ordinal() + ": " + s.name() + " (" + s.getGermanLabel() + ")");
}

// Type-safe switch expression with enums
String nextStep = switch (status) {
    case PENDING -> "Pack items in warehouse";
    case SHIPPED -> "Wait for courier delivery";
    case DELIVERED -> "Order completed";
    case CANCELLED -> "Issue refund if paid";
};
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
// - Accessor methods: item.name(), item.price(), item.quantity() (NO 'get' prefix!)
// - Complete toString(), equals(), and hashCode() implementations!
public record InvoiceItem(String name, double price, int quantity) {

    // Compact Constructor (der kompakte Konstruktor) for validation!
    public InvoiceItem {
        if (price < 0) {
            throw new IllegalArgumentException("Price cannot be negative: " + price);
        }
        if (quantity <= 0) {
            throw new IllegalArgumentException("Quantity must be at least 1");
        }
    }

    // You can still add custom methods inside a record!
    public double totalLinePrice() {
        return price * quantity;
    }
}
```

> [!NOTE]
> **Record Rules (*Regeln für Datensatzklassen*)**:
> * All fields declared in the record header are implicitly `private final` (**Immutable Data Carrier (*der unveränderliche Datenträger*)**).
> * A `record` **cannot** `extends` another class (it already implicitly extends `java.lang.Record`) and is implicitly `final`.
> * However, a `record` **can** `implements` one or more **Interfaces (*die Schnittstellen*)**!

---

## 5. Extra Topic: Functional Interfaces (*die Funktionalen Schnittstellen*) & Lambda Expressions (*die Lambda-Ausdrücke*)

Now that you know **Interfaces (*die Schnittstellen*)**, you are ready for one of modern Java's most powerful features (introduced in Java 8): **Lambda Expressions (*die Lambda-Ausdrücke*)**!

### What is a Functional Interface? (*Was ist eine Funktionale Schnittstelle?*)
A **Functional Interface (*die Funktionale Schnittstelle*)** is an interface that contains **exactly one abstract method** (also called a **SAM — Single Abstract Method (*die einzelne abstrakte Methode*)**). It may still have `default` or `static` methods.
We mark it with `@FunctionalInterface` so the compiler verifies that there is strictly one abstract method:

```java
package milestone09;

@FunctionalInterface
public interface DiscountPolicy {
    // Exactly ONE abstract method!
    double apply(double originalPrice);
}
```

### From Anonymous Inner Class (*Anonyme Innere Klasse*) to Lambda Expression (*Lambda-Ausdruck*)
Suppose we want a `DiscountPolicy` that gives a 10% discount. Previously, if we didn't want to create a separate `.java` file just for one formula, we had to write a verbose **Anonymous Inner Class (*die anonyme innere Klasse*)**:

```java
// Old way: Anonymous Inner Class (viel Schreibaufwand!)
DiscountPolicy tenPercentOffOld = new DiscountPolicy() {
    @Override
    public double apply(double originalPrice) {
        return originalPrice * 0.90;
    }
};

// Modern way: Lambda Expression (der Lambda-Ausdruck)
DiscountPolicy tenPercentOff = price -> price * 0.90;
```

Look how clean that is! A **Lambda Expression (*der Lambda-Ausdruck*)** is essentially an **anonymous method** (a function without a name) that directly implements the single abstract method of a Functional Interface.

### Anatomy of a Lambda Expression (*Aufbau eines Lambda-Ausdrucks*)

```text
(parameter1, parameter2)  ->  { method body }
   Parameterliste        Pfeil   Lambda-Rumpf
```

### Lambda Syntax Variations (*Syntaxvarianten von Lambda-Ausdrücken*)

| Form (*Variante*) | Example (*Beispiel*) | Rule (*Regel*) |
| :--- | :--- | :--- |
| **No parameters** | `() -> System.out.println("Ready!")` | Empty `()` is required. |
| **One parameter** | `p -> p * 0.85` | Parentheses `()` and type are optional. |
| **Multiple parameters** | `(a, b) -> a + b` | Parentheses `()` are required. |
| **Explicit parameter types** | `(double a, double b) -> a + b` | Allowed, but compiler usually infers types automatically (**Type Inference (*die Typinferenz*)**). |
| **Single expression body** | `(a, b) -> a * b` | `{ }` and `return` are omitted automatically! |
| **Multi-line block body** | `(price, vip) -> { double r = vip ? 0.8 : 0.95; return price * r; }` | Must use `{ }` and explicit `return` (if non-`void`). |

### Passing Behavior as a Parameter (*Verhalten als Parameter übergeben*)
The real power of Lambdas is passing **behavior** (code) directly into methods, just like passing data:

```java
public class PricingDemo {
    public static void printFinalPrice(double price, DiscountPolicy policy) {
        double discounted = policy.apply(price);
        System.out.printf("Original: %.2f EUR -> Final: %.2f EUR%n", price, discounted);
    }

    public static void main(String[] args) {
        // Pass different DiscountPolicy implementations inline as Lambdas!
        printFinalPrice(100.0, price -> price * 0.90);                 // 10% off -> 90.00 EUR
        printFinalPrice(100.0, price -> Math.max(0, price - 15.0));    // 15 EUR coupon -> 85.00 EUR
        printFinalPrice(100.0, price -> price);                        // No discount -> 100.00 EUR
    }
}
```

### Standard Functional Interfaces (`java.util.function`) & Method References (`::`)
Java already provides ready-to-use Functional Interfaces in `java.util.function` (which we will explore deeply alongside Streams in **Milestone 14**):
* **`Predicate<T>`**: Takes `T`, returns `boolean` (e.g., `item -> item.price() > 20`).
* **`Consumer<T>`**: Takes `T`, returns `void` (e.g., `msg -> System.out.println(msg)`).
* **`Function<T, R>`**: Takes `T`, returns `R` (e.g., `s -> s.length()`).
* **`Supplier<T>`**: Takes nothing, returns `T` (e.g., `() -> Math.random()`).

When a lambda simply forwards its argument directly to an existing method, you can shorten it even further using a **Method Reference (`::` — *die Methodenreferenz*)**:
```java
Consumer<String> printerLambda = msg -> System.out.println(msg);
Consumer<String> printerRef    = System.out::println; // Method Reference!
printerRef.accept("Hello Lambda!");
```

> [!WARNING]
> **Effectively Final Rule (*die Regel für effektiv finale Variablen*)**:
> A lambda expression can read local variables from its surrounding method **only** if those variables are `final` or **Effectively Final (*effektiv final*)** (meaning their value is never reassigned after initialization).
> ```java
> double taxRate = 0.19; // Effectively final (never changed)
> DiscountPolicy withTax = price -> price * (1 + taxRate); // ✅ Works!
> // taxRate = 0.07; // ❌ If you reassign taxRate anywhere, the lambda won't compile!
> ```

---

# 🛠️ Milestone 9 Checkpoint: Hands-On Exercises & Mini-Project

Create your solution files in `src/main/java/milestone09`.

---

### ✏️ Exercise 1: Abstract Geometric Shapes (`Shape`, `Circle`, `Rectangle`) (*Abstrakte Formen*)
Create a shape hierarchy in `src/main/java/milestone09`:
1. Create an **Abstract Class (*die Abstrakte Klasse*)** `Shape`:
   * Attribute: `protected String name;`
   * Constructor: `public Shape(String name)`
   * **Abstract Methods (*die Abstrakten Methoden*)**: `public abstract double getArea();` and `public abstract double getPerimeter();`
   * Concrete method: `public void printSummary()` that prints the shape's `name`, `getArea()`, and `getPerimeter()`.
2. Create two **Concrete Subclasses (*die konkreten Unterklassen*)**: `Circle extends Shape` and `Rectangle extends Shape` that implement `getArea()` and `getPerimeter()`.
3. Test them polymorphically inside a `Shape[]` array in `main`.

---

### ✏️ Exercise 2: Smart Home Interfaces, Enums & Lambda Actions (*Smart-Home-Schnittstellen, Aufzählungstypen & Lambdas*)
Create a Smart Home device control system in `src/main/java/milestone09`:
1. Create an `enum RoomType` (**Enumeration (*der Aufzählungstyp*)**) with values `LIVING_ROOM`, `BEDROOM`, `KITCHEN`, `OFFICE`.
2. Create two **Interfaces (*die Schnittstellen*)**:
   * `Switchable` with methods `void turnOn()`, `void turnOff()`, and `boolean isOn()`.
   * `Dimmable` with method `void setBrightness(int percent)`.
3. Create a **Functional Interface (*die Funktionale Schnittstelle*)** `@FunctionalInterface interface LampScene` with one abstract method `void apply(SmartLamp lamp)`.
4. Create a class `SmartLamp implements Switchable, Dimmable` (**Multiple Interface Implementation (*die Mehrfachimplementierung*)**) with attributes `String deviceName`, `RoomType room`, `boolean on`, and `int brightness`.
5. In `main`, create a `SmartLamp[]` array and write a helper method `applyScene(SmartLamp[] lamps, LampScene scene)` that runs a **Lambda Expression (*der Lambda-Ausdruck*)** on every lamp—for example, a *"Movie Night"* lambda (`lamp -> { lamp.turnOn(); lamp.setBrightness(20); }`) and an *"All Off"* lambda (`lamp -> lamp.turnOff()`).

---

### 🏆 Mini-Project 9: E-Commerce Checkout Engine (*das E-Commerce-Bezahlsystem*)
Combine **Abstract Classes (*Abstrakte Klassen*)**, **Interfaces (*Schnittstellen*)**, **Enums (*Aufzählungstypen*)**, **Records (*Datensatzklassen*)**, and **Lambda Expressions (*Lambda-Ausdrücke*)** in `src/main/java/milestone09`:
1. **`Currency` (`enum`)**: Values `EUR("€")`, `USD("$")`, `GBP("£")` with a `symbol` attribute and getter.
2. **`CartItem` (`record`)**: `public record CartItem(String productName, double unitPrice, int quantity)` with a **Compact Constructor (*kompakter Konstruktor*)** validating `unitPrice >= 0` and `quantity > 0`, plus an instance method `public double subtotal()`.
3. **`Refundable` (`interface`)**: Method `boolean refund(double amount);`.
4. **`DiscountRule` (`@FunctionalInterface`)**: Method `double applyDiscount(double subtotal);`.
5. **`PaymentMethod` (`abstract class`)**:
   * Attributes: `protected String accountIdentifier;` and `protected Currency currency;`
   * Abstract method: `public abstract boolean authorizeAndPay(double totalAmount);`
6. Create two concrete subclasses of `PaymentMethod`:
   * **`PayPalPayment extends PaymentMethod implements Refundable`**
   * **`BankTransferPayment extends PaymentMethod`**
7. In **`CheckoutApp.java`**:
   * Create an array of `CartItem` records and calculate the cart subtotal.
   * Define at least two `DiscountRule` **Lambda Expressions (*Lambda-Ausdrücke*)** (e.g. a 10% loyalty discount and a 5 EUR flat voucher) and apply one to compute the final total.
   * Pay for the order polymorphically using a `PaymentMethod`, and check with `if (payment instanceof Refundable refundable)` whether a refund can be issued!
