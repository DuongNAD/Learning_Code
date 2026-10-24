package utils;

import java.io.ByteArrayInputStream;
import java.io.InputStream;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Scanner;

public class ValidatorTest {

    public static void main(String[] args) {
        System.out.println("=== RUNNING ADVANCED VALIDATOR UNIT TESTS ===");
        testNormalizeName();
        testMinMaxArgumentValidation();
        testSimulatedConsoleInput();
        System.out.println("=== ALL ADVANCED VALIDATOR TESTS PASSED ===");
    }

    private static void testNormalizeName() {
        // Standard case
        assert "Nguyen Van A".equals(Validator.normalizeName("   nguYen   vAn   a  "));
        
        // Vietnamese diacritics
        assert "Đoàn Thị Bình".equals(Validator.normalizeName("  đOÀn   thỊ   bÌnh  "));
        
        // Single letter and tabs
        assert "A".equals(Validator.normalizeName("\t a \t"));
        
        // Empty / null cases
        assert "".equals(Validator.normalizeName(""));
        assert "".equals(Validator.normalizeName("    "));
        assert "".equals(Validator.normalizeName(null));
        
        // Non-breaking space
        assert "Tran Van B".equals(Validator.normalizeName("Tran\u00A0Van\u00A0B"));

        System.out.println("[PASS] testNormalizeName passed all edge cases");
    }

    private static void testMinMaxArgumentValidation() {
        try {
            Validator.getInt("Prompt: ", "Error", 10, 5);
            assert false : "Expected IllegalArgumentException when min > max in getInt";
        } catch (IllegalArgumentException e) {
            // Expected
        }

        try {
            Validator.getDouble("Prompt: ", "Error", 100.0, 50.0);
            assert false : "Expected IllegalArgumentException when min > max in getDouble";
        } catch (IllegalArgumentException e) {
            // Expected
        }

        try {
            Validator.getPhone("Prompt: ", 12, 10);
            assert false : "Expected IllegalArgumentException when minDigits > maxDigits in getPhone";
        } catch (IllegalArgumentException e) {
            // Expected
        }

        System.out.println("[PASS] testMinMaxArgumentValidation passed");
    }

    private static void testSimulatedConsoleInput() {
        // Simulated inputs sequence:
        // 1. getString: "" -> "   " -> "Valid String"
        // 2. getInt (1-10): "abc" -> "15" -> "-1" -> "5"
        // 3. getDouble (0.0-100.0): "NaN" -> "Infinity" -> "150.5" -> "75.5"
        // 4. getDate (dd/MM/yyyy):
        //    - "31/02/2024" (invalid leap/month)
        //    - "29/02/2024extra" (trailing garbage)
        //    - "2/3/2024" (missing leading zeros for dd/MM)
        //    - "29/02/2024" (valid leap date)
        // 5. getYesNo: "maybe" -> "YES"
        // 6. getEmail: "bad_email" -> "john.doe@fpt.edu.vn"
        // 7. getPhone (min 10 digits): "12345" -> "09876543210" (11 digits, valid)
        // 8. getPhone (strict 10-11): "123456789012" (12 digits, rejected) -> "0987654321" (10 digits, valid)

        String simulatedInput = 
            "\n" +
            "   \n" +
            "Valid String\n" +
            "abc\n" +
            "15\n" +
            "-1\n" +
            "5\n" +
            "NaN\n" +
            "Infinity\n" +
            "150.5\n" +
            "75.5\n" +
            "31/02/2024\n" +
            "29/02/2024extra\n" +
            "2/3/2024\n" +
            "29/02/2024\n" +
            "maybe\n" +
            "YES\n" +
            "bad_email\n" +
            "john.doe@fpt.edu.vn\n" +
            "12345\n" +
            "09876543210\n" +
            "123456789012\n" +
            "0987654321\n";

        InputStream originalIn = System.in;
        try {
            ByteArrayInputStream testIn = new ByteArrayInputStream(simulatedInput.getBytes());
            Validator.setScanner(new Scanner(testIn));

            // Test getString
            String s = Validator.getString("Enter string: ", "Empty string!");
            assert "Valid String".equals(s) : "getString failed: " + s;
            System.out.println("[PASS] getString -> " + s);

            // Test getInt
            int i = Validator.getInt("Enter int (1-10): ", "Invalid integer!", 1, 10);
            assert i == 5 : "getInt failed: " + i;
            System.out.println("[PASS] getInt -> " + i);

            // Test getDouble (handles NaN and Infinity rejection)
            double d = Validator.getDouble("Enter double (0-100): ", "Invalid double!", 0.0, 100.0);
            assert Math.abs(d - 75.5) < 0.001 : "getDouble failed: " + d;
            System.out.println("[PASS] getDouble -> " + d);

            // Test getDate (rejects 31/02/2024, 29/02/2024extra, 2/3/2024; accepts 29/02/2024)
            Date date = Validator.getDate("Enter date (dd/MM/yyyy): ", "Invalid date!", "dd/MM/yyyy");
            SimpleDateFormat sdf = new SimpleDateFormat("dd/MM/yyyy");
            assert "29/02/2024".equals(sdf.format(date)) : "getDate failed: " + sdf.format(date);
            System.out.println("[PASS] getDate -> " + sdf.format(date));

            // Test getYesNo
            boolean yn = Validator.getYesNo("Confirm?");
            assert yn : "getYesNo failed: expected true";
            System.out.println("[PASS] getYesNo -> " + yn);

            // Test getEmail
            String email = Validator.getEmail("Enter email: ");
            assert "john.doe@fpt.edu.vn".equals(email) : "getEmail failed: " + email;
            System.out.println("[PASS] getEmail -> " + email);

            // Test getPhone (default min 10 digits)
            String phone = Validator.getPhone("Enter phone: ");
            assert "09876543210".equals(phone) : "getPhone failed: " + phone;
            System.out.println("[PASS] getPhone (>=10 digits) -> " + phone);

            // Test getPhone with exact bounds (10-11 digits)
            String boundedPhone = Validator.getPhone("Enter phone (10-11): ", 10, 11);
            assert "0987654321".equals(boundedPhone) : "getPhone bounded failed: " + boundedPhone;
            System.out.println("[PASS] getPhone (10-11 digits) -> " + boundedPhone);

        } finally {
            System.setIn(originalIn);
        }
    }
}
