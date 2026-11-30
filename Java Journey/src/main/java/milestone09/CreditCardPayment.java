package milestone09;

public class CreditCardPayment implements Payable {
    private String cardHolder;
    private String maskedCardNummer;

    public CreditCardPayment(String cardHolder, String maskedCardNummer) {
        this.cardHolder = cardHolder;
        this.maskedCardNummer = maskedCardNummer;
    }

    public boolean processPayment(double amount) {
        if (!Payable.isValidAmount(amount)) {
            System.out.println("Invalid Payment Amount!");
            return false;
        } else {
            System.out.println("Valid Payment Amount");
            System.out.printf("Charging %.2f EUR to credit card %s (%s)%n", amount, maskedCardNummer, cardHolder);
            return true;
        }
    }

    @Override
    public String getPaymentReceipt() {
        return "Credit Card receipt for " + cardHolder;
    }
}
