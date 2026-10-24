# Sprint 5: Regex, Strict Date Validation & File I/O Persistence

> **Target:** Master Regular Expressions for pattern validation, conquer Date parsing pitfalls, and implement leak-proof CSV File I/O with `try-with-resources`.

---

## 1. Regular Expressions (Regex) Cheat Sheet for FPT Labs

| Requirement | Regular Expression Pattern | Explanation |
| :--- | :--- | :--- |
| **Phone (10-11 digits)** | `^\\d{10,11}$` | Exactly 10 to 11 digits |
| **Standard Email** | `^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$` | Standard email format |
| **FPT Student Code** | `^[A-Z]{2}\\d{6}$` (e.g. SE123456) | 2 uppercase letters + 6 digits |
| **Date (DD/MM/YYYY)** | `^\\d{2}/\\d{2}/\\d{4}$` | Preliminary syntactic format check |
| **Time (HH:mm)** | `^([01]\\d|2[0-3]):[0-5]\\d$` | 00:00 to 23:59 |

**Syntax Pattern in Java:**
```java
if (input.matches("^[A-Z]{2}\\d{6}$")) {
    // Valid FPT Roll Number
}
```

---

## 2. The Strict Date Parsing Traps (The 2 Deadly Pitfalls)

### Pitfall A: Lenient Parsing by Default
`SimpleDateFormat` by default is **lenient**. If a user enters `32/01/2024`, it quietly converts it into `01/02/2024` without throwing an exception!
**Fix:** Always invoke `sdf.setLenient(false);`.

### Pitfall B: Trailing Characters & Non-Strict Pattern Matching
Even with `setLenient(false)`, calling `sdf.parse("29/02/2024extra")` or `sdf.parse("2/3/2024")` will **STILL SUCCEED**!
Why? Because `parse(String)` stops at the first unrecognized character and only throws if index 0 failed. It does not check if the whole string was consumed!

### The Bulletproof Enterprise Fix
```java
SimpleDateFormat sdf = new SimpleDateFormat("dd/MM/yyyy");
sdf.setLenient(false);

ParsePosition pos = new ParsePosition(0);
Date date = sdf.parse(input, pos);

// 1. Must parse successfully
// 2. Must consume 100% of input string (no trailing garbage)
// 3. Formatted date must strictly match input (enforces leading zeros 02/03/2024)
if (date == null || pos.getIndex() != input.length() || !sdf.format(date).equals(input)) {
    throw new ParseException("Invalid date format or value", pos.getErrorIndex());
}
```

---

## 3. CSV File Persistence: Read & Write

### File Writing (try-with-resources)
```java
public void saveToFile(String filePath, List<Student> list) throws IOException {
    try (BufferedWriter bw = new BufferedWriter(new FileWriter(filePath))) {
        for (Student s : list) {
            // CSV: id,name,score
            String line = String.format("%s,%s,%.2f", s.getId(), s.getName(), s.getScore());
            bw.write(line);
            bw.newLine();
        }
    }
}
```

### File Reading (Robust token parsing)
```java
public List<Student> loadFromFile(String filePath) throws IOException {
    List<Student> list = new ArrayList<>();
    File file = new File(filePath);
    if (!file.exists()) {
        return list; // Return empty list if first run
    }

    try (BufferedReader br = new BufferedReader(new FileReader(file))) {
        String line;
        while ((line = br.readLine()) != null) {
            line = line.trim();
            if (line.isEmpty()) continue;
            String[] tokens = line.split(",");
            if (tokens.length >= 3) {
                String id = tokens[0].trim();
                String name = tokens[1].trim();
                double score = Double.parseDouble(tokens[2].trim());
                list.add(new Student(id, name, score));
            }
        }
    }
    return list;
}
```

---

## 4. 1-Minute Socratic Check
**Lecturer Question:** *"Why do we use `try-with-resources` instead of closing readers/writers in a `finally` block?"*  
**Winning Answer:** *"Because `try-with-resources` automatically invokes `close()` on any class implementing `AutoCloseable`, even if an exception occurs mid-write, preventing OS file handle leaks and redundant nested try-catch blocks."*
