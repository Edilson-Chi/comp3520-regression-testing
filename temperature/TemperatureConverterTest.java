public class TemperatureConverterTest {
    public static void main(String[] args) {
        TemperatureConverter converter = new TemperatureConverter();
        check(converter, 32, 0);
        check(converter, 68, 20);
        check(converter, 31, -5.0 / 9.0);
        check(converter, -30, -310.0 / 9.0);
    }

    private static void check(TemperatureConverter converter, double input, double expected) {
        double actual = converter.fahrenheitToCelsius(input);
        if (!(Math.abs(expected - actual) <= 1e-9)) {
            throw new AssertionError(input + " F: expected " + expected + ", got " + actual);
        }
        System.out.println("PASS: " + input + " F -> " + actual + " C");
    }
}
