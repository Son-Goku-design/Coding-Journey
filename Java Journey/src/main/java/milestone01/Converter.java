package milestone01;

public class Converter {
    public static void main(String[] args) {

        // Temperature Converter
        double tempCel = 24.5;
        double tempFahr;
        // Calculation
        tempFahr = (tempCel * 1.8) + 32;
        System.out.println("Temp in Celsius: " + tempCel);
        System.out.println("Temp in Fahrenheit: " + tempFahr);

        // Time Converter
        int totalSec = 3665;
        int hours = totalSec / 3600;
        int remSecAftHours = totalSec % 3600;
        int minutes = remSecAftHours / 60;
        int finalLeftSec = remSecAftHours % 60;

        System.out.println("Total Hours in " + totalSec + " : " + hours);
        System.out.println("Total Minutes in " + remSecAftHours + " : " + minutes);
        System.out.println("left Over Seconds: " + finalLeftSec);
    }
}
