package milestone09;

public class DiscountPolicyDemo {

    public static void main(String[] args) {
        // Old Way: Anonymous Inner Class
        DiscountPolicy tenPercentOfffold = new DiscountPolicy() {
            @Override
            public double apply(double originalPrice) {
                return originalPrice * 0.9;
            }
        };

        // Modern Way: Lamda Exression
        DiscountPolicy tenPercentOffold = price -> price * 0.90;

        System.out.println(tenPercentOfffold.apply(100.00));
        System.out.println(tenPercentOfffold.apply(45.00));
    }
}
