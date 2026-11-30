package milestone09;

public class OrderStatusDemo {
    public static void main(String[] args) {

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
    }
}
