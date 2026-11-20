package milestone01;

public class TypeCastingPractice {
    public static void main(String[] args) {
        // Constant Variable
        final double PI = 3.14159;
        int radius = 7;
        double exactArea = PI * radius * radius;
        int truncatedArea = (int) exactArea;

        // Printing radius and both areas
        System.out.println("Radius of Circle: " + radius);
        System.out.println("Exact Area of Circle: " + String.format("%.2f", exactArea));
        System.out.println("Truncated Area: " + truncatedArea);
    }
}
