package milestone09;

@FunctionalInterface
public interface DiscountPolicy {

    // Exactly only one abstract method!
    double apply(double originalPrice) ;
}
