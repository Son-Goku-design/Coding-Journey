package Milestone09Project;

public class Circle extends Shape {
    // Circle Attribute
    private double radius;

    // Constructor
    public Circle(String name, double radius) {
        super(name);
        this.radius = radius;
    }

    // Method Overriding
    @Override
    public double getArea() {
        return Math. PI * this.radius * this.radius;
    }

    @Override
    public double getPerimeter() {
        return Math.PI * 2 * this.radius;
    }
}
