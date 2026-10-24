package utils;

import java.text.ParseException;
import java.text.ParsePosition;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Scanner;

/**
 * Crash-proof Console Validator Utility for Java LAB211.
 * Design Philosophy:
 * 1. ALWAYS read user input using scanner.nextLine().trim() to completely avoid the Scanner buffer trap.
 * 2. Infinite while(true) loop with try-catch blocks until the user inputs valid data.
 * 3. Never throw unhandled exceptions to the caller; report human-readable error messages.
 * 4. Strict date verification ensuring full string consumption and exact canonical formatting.
 * 5. Arithmetic sanitation rejecting NaN and Infinite floating-point inputs.
 */
public final class Validator {

    private static Scanner scanner = new Scanner(System.in);

    // Private constructor to prevent instantiation (Utility class)
    private Validator() {
        throw new UnsupportedOperationException("Utility class cannot be instantiated");
    }

    /**
     * Replaces the internal Scanner (e.g. for automated unit tests).
     *
     * @param newScanner Scanner to use.
     */
    public static void setScanner(Scanner newScanner) {
        scanner = (newScanner != null) ? newScanner : new Scanner(System.in);
    }

    /**
     * Reads a non-empty string from console.
     *
     * @param prompt Message displayed to prompt user.
     * @param errorMsg Message displayed when input is empty.
     * @return Trimmed non-empty string.
     */
    public static String getString(String prompt, String errorMsg) {
        while (true) {
            System.out.print(prompt);
            System.out.flush();
            String input = scanner.nextLine().trim();
            if (!input.isEmpty()) {
                return input;
            }
            System.out.flush();
            System.err.println(errorMsg);
            System.err.flush();
        }
    }

    /**
     * Reads a string that must match a given regular expression.
     *
     * @param prompt Message displayed to prompt user.
     * @param errorMsg Message displayed when input does not match regex.
     * @param regex Regular expression pattern to validate against.
     * @return Trimmed string matching regex.
     */
    public static String getStringMatching(String prompt, String errorMsg, String regex) {
        while (true) {
            String input = getString(prompt, errorMsg);
            if (input.matches(regex)) {
                return input;
            }
            System.out.flush();
            System.err.println(errorMsg);
            System.err.flush();
        }
    }

    /**
     * Reads an integer within a specified range [min, max].
     *
     * @param prompt Message displayed to prompt user.
     * @param errorMsg Message displayed when input is not an integer.
     * @param min Minimum allowable integer value (inclusive).
     * @param max Maximum allowable integer value (inclusive).
     * @return Validated integer.
     */
    public static int getInt(String prompt, String errorMsg, int min, int max) {
        if (min > max) {
            throw new IllegalArgumentException("min (" + min + ") must be <= max (" + max + ")");
        }
        while (true) {
            System.out.print(prompt);
            System.out.flush();
            String input = scanner.nextLine().trim();
            try {
                int value = Integer.parseInt(input);
                if (value >= min && value <= max) {
                    return value;
                }
                System.out.flush();
                System.err.println("Value must be in range [" + min + ", " + max + "].");
                System.err.flush();
            } catch (NumberFormatException e) {
                System.out.flush();
                System.err.println(errorMsg);
                System.err.flush();
            }
        }
    }

    /**
     * Reads any valid integer without range constraints.
     *
     * @param prompt Message displayed to prompt user.
     * @param errorMsg Message displayed when input is not an integer.
     * @return Validated integer.
     */
    public static int getInt(String prompt, String errorMsg) {
        return getInt(prompt, errorMsg, Integer.MIN_VALUE, Integer.MAX_VALUE);
    }

    /**
     * Reads a double within a specified range [min, max].
     * Rejects NaN and Infinite floating-point values.
     *
     * @param prompt Message displayed to prompt user.
     * @param errorMsg Message displayed when input is not a number.
     * @param min Minimum allowable double value (inclusive).
     * @param max Maximum allowable double value (inclusive).
     * @return Validated double.
     */
    public static double getDouble(String prompt, String errorMsg, double min, double max) {
        if (min > max) {
            throw new IllegalArgumentException("min (" + min + ") must be <= max (" + max + ")");
        }
        while (true) {
            System.out.print(prompt);
            System.out.flush();
            String input = scanner.nextLine().trim();
            try {
                double value = Double.parseDouble(input);
                if (Double.isNaN(value) || Double.isInfinite(value)) {
                    throw new NumberFormatException("Value cannot be NaN or Infinite");
                }
                if (value >= min && value <= max) {
                    return value;
                }
                System.out.flush();
                System.err.println("Value must be in range [" + min + ", " + max + "].");
                System.err.flush();
            } catch (NumberFormatException e) {
                System.out.flush();
                System.err.println(errorMsg);
                System.err.flush();
            }
        }
    }

    /**
     * Reads any valid double without range constraints.
     *
     * @param prompt Message displayed to prompt user.
     * @param errorMsg Message displayed when input is not a number.
     * @return Validated double.
     */
    public static double getDouble(String prompt, String errorMsg) {
        return getDouble(prompt, errorMsg, -Double.MAX_VALUE, Double.MAX_VALUE);
    }

    /**
     * Reads and strictly parses a Date object using a specified date format.
     * Lenient mode is disabled and the entire input string is checked to guarantee
     * no trailing garbage characters and full canonical pattern conformance.
     *
     * @param prompt Message displayed to prompt user.
     * @param errorMsg Message displayed when input is not a valid date.
     * @param pattern Date format pattern (e.g., "dd/MM/yyyy" or "dd-MM-yyyy").
     * @return Valid parsed Date object.
     */
    public static Date getDate(String prompt, String errorMsg, String pattern) {
        String effectivePattern = (pattern != null && !pattern.trim().isEmpty()) ? pattern : "dd/MM/yyyy";
        SimpleDateFormat sdf = new SimpleDateFormat(effectivePattern);
        sdf.setLenient(false);
        while (true) {
            System.out.print(prompt);
            System.out.flush();
            String input = scanner.nextLine().trim();
            try {
                ParsePosition pos = new ParsePosition(0);
                Date date = sdf.parse(input, pos);
                if (date == null || pos.getIndex() != input.length() || !sdf.format(date).equals(input)) {
                    throw new ParseException("Strict format mismatch", pos.getErrorIndex());
                }
                return date;
            } catch (ParseException e) {
                System.out.flush();
                System.err.println(errorMsg + " (Expected format: " + effectivePattern + ")");
                System.err.flush();
            }
        }
    }

    /**
     * Prompts the user for a Yes/No confirmation (Y/N).
     * Accepts 'Y', 'YES', 'N', 'NO' case-insensitively.
     *
     * @param prompt Message displayed to prompt user.
     * @return true if user confirms Yes, false if No.
     */
    public static boolean getYesNo(String prompt) {
        while (true) {
            System.out.print(prompt + " (Y/N): ");
            System.out.flush();
            String input = scanner.nextLine().trim();
            if (input.equalsIgnoreCase("Y") || input.equalsIgnoreCase("YES")) {
                return true;
            } else if (input.equalsIgnoreCase("N") || input.equalsIgnoreCase("NO")) {
                return false;
            }
            System.out.flush();
            System.err.println("Please input only 'Y' (Yes) or 'N' (No).");
            System.err.flush();
        }
    }

    /**
     * Reads an email address validating standard email format.
     *
     * @param prompt Message displayed to prompt user.
     * @return Validated email string.
     */
    public static String getEmail(String prompt) {
        String emailRegex = "^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$";
        return getStringMatching(prompt, "Invalid email address format (e.g. user@fpt.edu.vn)!", emailRegex);
    }

    /**
     * Reads a phone number with minimum 10 digits.
     *
     * @param prompt Message displayed to prompt user.
     * @return Validated phone string.
     */
    public static String getPhone(String prompt) {
        return getStringMatching(prompt, "Phone number must contain at least 10 digits!", "^\\d{10,}$");
    }

    /**
     * Reads a phone number constrained to a specific digit count range [minDigits, maxDigits].
     *
     * @param prompt Message displayed to prompt user.
     * @param minDigits Minimum number of digits.
     * @param maxDigits Maximum number of digits.
     * @return Validated phone string.
     */
    public static String getPhone(String prompt, int minDigits, int maxDigits) {
        if (minDigits < 0 || minDigits > maxDigits) {
            throw new IllegalArgumentException("minDigits (" + minDigits + ") must be <= maxDigits (" + maxDigits + ")");
        }
        String phoneRegex = "^\\d{" + minDigits + "," + maxDigits + "}$";
        return getStringMatching(prompt, "Phone number must contain " + minDigits + " to " + maxDigits + " digits!", phoneRegex);
    }

    /**
     * Normalizes a human name string: removes redundant spaces, replaces non-breaking spaces,
     * and capitalizes the first letter of each word (e.g., "  nguYen   vAn  a " -> "Nguyen Van A").
     *
     * @param name Raw name string.
     * @return Clean standardized name string, or empty string if input is null or whitespace.
     */
    public static String normalizeName(String name) {
        if (name == null) {
            return "";
        }
        String cleaned = name.replace('\u00A0', ' ').trim();
        if (cleaned.isEmpty()) {
            return "";
        }
        String[] words = cleaned.toLowerCase().split("\\s+");
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < words.length; i++) {
            if (!words[i].isEmpty()) {
                sb.append(Character.toUpperCase(words[i].charAt(0)))
                  .append(words[i].substring(1));
                if (i < words.length - 1) {
                    sb.append(" ");
                }
            }
        }
        return sb.toString();
    }
}
