package Milestone09Project;

public class ShapeDemo {
    public static void main(String[] args) {

        Circle circle = new Circle("Circle", 4.00);
        Rectangle rectangle = new Rectangle("Rectangle", 6.5, 3.5);

        Shape[] geometricFig = {circle, rectangle};

        for (Shape shape : geometricFig) {
            shape.printSummary();
        }
    }
}
