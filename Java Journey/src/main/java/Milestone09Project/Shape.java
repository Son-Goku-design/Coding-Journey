package Milestone09Project;

public abstract class Shape {

    // Attribute
    protected String name;

    // Constructor
    public Shape(String name) {
        this.name = name;
    }

    // Abstract methods
    public abstract double getArea();
    public abstract double getPerimeter();

    // Concrete Method
    public void printSummary() {
        System.out.printf("Shape : %s, Area: %.2f sqrmeter, Perimeter: %.2f meter %n", this.name, this.getArea(), this.getPerimeter() );
    }
}
