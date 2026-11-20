package milestone01;
import java.util.Scanner;

public class InvoiceCalculator {
    public static void main(String[] args) {
        // Constant
        final double VAT_RATE = 0.19;

        // Scannner Object
        Scanner scanner = new Scanner(System.in);

        // Asking User for Input
        System.out.println("Enter the client's name: ");
        String name = scanner.nextLine();
        scanner.next();

        System.out.println("Enter number of Hours worked: ");
        int hours = scanner.nextInt();

        System.out.println("Enter hourly wage in Euros: ");
        double hourlyWage = scanner.nextDouble();
    }
}
