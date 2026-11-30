package Milestone09Project;

public class Rectangle extends Shape {
    // Rectangle Attributes
    private double length;
    private double breadth;

    // Rectangle Constructor
    public Rectangle(String name, double breadth, double length) {
        super(name);
        this.breadth = breadth;
        this.length = length;
    }

    // Method Overriding
    @Override
    public double getArea() {
        return this.length * this.breadth;
    }

    @Override
    public double getPerimeter() {
        return (this.length + this.breadth) * 2;
    }
}
