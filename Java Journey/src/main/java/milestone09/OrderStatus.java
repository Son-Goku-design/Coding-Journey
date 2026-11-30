package milestone09;

public enum OrderStatus {
    PENDING("In Bearbeitung"),
    SHIPPED("Versandt"),
    DELIVERED("Zugestellt"),
    CANCELLED("Storniert");

    private final String germanLabel;

    // Enum Constructor -> Implicitly always private
    OrderStatus(String germanLabel) {
        this.germanLabel = germanLabel;
    }

    public String getGermanLabel() {
        return this.germanLabel;
    }
}
