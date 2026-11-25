package milestone09;

public abstract class Shape {
    // Attribute
    protected String color;

    // Constructor
    public Shape(String color) {
        this.color = color;
    }

    // Concrete method
    public String getColor() {
        return this.color;
    }

    // Abstract method -> No method body, ends with (;)
    public abstract double calculateArea() ;
}
