package milestone09;

public interface Payable {
    // Implicitly 'public static final' constant
    double MAX_TRANSACTIONS_EURO = 10_000.00;

    // Implicitly 'public abstract'
    boolean processPayment(double amount);

    String getPaymentReceipt();

    // Default Method (die Standardmethode) - optional to override!
    default void printSecurityNotice() {
        System.out.println("256-Bit SSL Encrypted Transaction (Verschlüsselte Transaktion).");
    }

    // Static Interface Method (statische Schnittstellenmethode) - called via Payable.isValidAmount(...)
    static boolean isValidAmount(double amount) {
        return amount > 0 && amount <= MAX_TRANSACTIONS_EURO;
    }
}
