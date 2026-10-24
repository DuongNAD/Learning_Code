# FPT LAB211 Viva Defense Master Guide
### The 60-Second Live-Refactoring Cheat Sheet & Oral Exam Blueprint

---

## 1. Anatomy of an FPT LAB211 Viva Session (15–20 Mins)

A standard LAB211 defense is a 1-on-1 live session with your lecturer divided into 3 distinct phases:

```
[Phase 1: 5 Mins]             [Phase 2: 7 Mins]             [Phase 3: 5 Mins]
Edge-Case Stress Test  --->   Code Audit & OOP Defense ---> Live Refactoring Challenge
(Lecturer types weird         (Lecturer asks why you        (Lecturer asks you to change
inputs to crash program)      used static/inheritance)      a feature in 1-2 minutes)
```

1. **Phase 1: Aggressive Edge-Case Testing:**
   - The lecturer types empty strings, spaces, negative numbers, floating points where integers are expected, strings where numbers are expected, and invalid dates (`31/02/2024`).
   - If your program crashes with `InputMismatchException` or `NumberFormatException`, you lose 2–3 points immediately.
2. **Phase 2: Architectural & Conceptual Questioning:**
   - The lecturer opens your code in NetBeans/IntelliJ and asks about OOP design decisions, memory models, and exception handling.
3. **Phase 3: Live Refactoring Challenge:**
   - The lecturer asks: *"Add a field"*, *"Change the sort order"*, or *"Add a new subclass"*.
   - You have 60 to 120 seconds to modify the code, recompile, and demonstrate it working live.

---

## 2. The 60-Second Live-Refactoring Cheat Sheet

### Scenario 1: "Change Sort Order from Ascending to Descending" (30 Seconds)
- **If using `Comparable<T>` (`compareTo` in Model):**
  ```java
  // Ascending:
  return this.name.compareToIgnoreCase(other.name);
  // Descending (Swap 'this' and 'other', or negate):
  return other.name.compareToIgnoreCase(this.name);
  ```
- **If comparing primitive numbers (e.g., score, age):**
  ```java
  // Ascending:
  return Double.compare(this.score, other.score);
  // Descending:
  return Double.compare(other.score, this.score);
  ```

---

### Scenario 2: "Sort by Multiple Fields (Score Descending, then Name Ascending)" (45 Seconds)
```java
list.sort((a, b) -> {
    int scoreComp = Double.compare(b.getScore(), a.getScore()); // Primary: Score Descending
    if (scoreComp != 0) {
        return scoreComp;
    }
    return a.getName().compareToIgnoreCase(b.getName());        // Secondary: Name Ascending
});
```

---

### Scenario 3: "Add a New Field to an Existing Entity" (60 Seconds)
*Example: Add `email` to `Student(id, name, score)`.*
1. **Model:**
   - Add field: `private String email;`
   - Update Constructor: `public Student(String id, String name, double score, String email) { ... }`
   - Generate Getter & Setter (`getEmail()`, `setEmail()`).
   - Update `toString()` or `display()`.
2. **View:**
   - Prompt input: `String email = Validator.getEmail("Enter email: ");`
   - Pass `email` to `new Student(...)`.
3. **Controller / File I/O (if applicable):**
   - Update CSV delimiter: `bw.write(s.getId() + "," + s.getName() + "," + s.getScore() + "," + s.getEmail());`

---

### Scenario 4: "Change Exact Match to Case-Insensitive Partial Match" (30 Seconds)
```java
// FROM:
if (item.getName().equals(query))
// TO:
if (item.getName().toLowerCase().contains(query.toLowerCase().trim()))
```

---

### Scenario 5: "Add a 4th Subclass under Polymorphic Hierarchy" (90 Seconds)
*Example: In Candidate Management, add `ManagerCandidate extends Candidate`.*
```java
public class ManagerCandidate extends Candidate {
    private int teamSize;

    public ManagerCandidate(String id, String firstName, String lastName, int birthDate,
                            String address, String phone, String email, int teamSize) {
        super(id, firstName, lastName, birthDate, address, phone, email, 3); // 3 = Manager
        this.teamSize = teamSize;
    }

    public int getTeamSize() { return teamSize; }
    public void setTeamSize(int teamSize) { this.teamSize = teamSize; }

    @Override
    public void showMe() {
        System.out.printf("%-10s | %-20s | Team: %-5d\n", id, getFullName(), teamSize);
    }
}
```
*Notice: Zero modification is needed in `CandidateManager` because `List<Candidate>` handles it polymorphically!*

---

## 3. Top 15 Tricky Viva Questions & Bulletproof Answers

### Q1: What is the difference between `==` and `.equals()`?
- **Answer:** `==` compares primitive values or reference memory addresses (whether both references point to the exact same object on the heap). `.equals()` is a method meant to compare the logical contents of two objects. By default, `Object.equals()` uses `==`, so domain classes must override it.

### Q2: Why must you override `hashCode()` if you override `equals()`?
- **Answer:** The Java contract states that if two objects are equal according to `equals()`, they must produce the identical integer from `hashCode()`. If broken, hash-based collections (`HashMap`, `HashSet`) will fail to find, insert, or deduplicate items correctly.

### Q3: Why does `Scanner.nextLine()` skip user input after `nextInt()`?
- **Answer:** `nextInt()` only consumes digit tokens up to whitespace, leaving the trailing newline character `\n` in the input buffer. The subsequent `nextLine()` consumes this residual `\n` immediately and terminates without waiting for user input. We solve this by reading everything via `nextLine().trim()` and parsing manually.

### Q4: Is Java Pass-by-Value or Pass-by-Reference?
- **Answer:** Java is **strictly Pass-by-Value**. When an object is passed as a method parameter, the *value of the object reference* (the memory pointer address) is copied. The method can mutate the contents of the referenced object, but reassigning the reference parameter inside the method will not affect the caller's variable.

### Q5: When should you use `Comparable` vs `Comparator`?
- **Answer:** Use `Comparable<T>` to define the single natural ordering for an entity class (implemented inside the class via `compareTo`). Use `Comparator<T>` to define multiple independent or pluggable sorting strategies (e.g., sort by name, sort by date) without modifying the original entity class.

### Q6: What is the difference between an `abstract class` and an `interface`?
- **Answer:** An abstract class represents an "IS-A" identity relationship, can maintain state (instance fields with constructors), and supports single inheritance. An interface represents a contract of capabilities ("CAN-DO"), supports multiple inheritance of type, and historically contains only public abstract methods and constants (Java 8+ added default/static methods).

### Q7: What is the difference between Checked and Unchecked Exceptions?
- **Answer:** Checked exceptions (`extends Exception`) represent recoverable external errors (e.g. `FileNotFoundException`, `ParseException`) enforced at compile time with mandatory `try-catch` or `throws`. Unchecked exceptions (`extends RuntimeException`) represent programming bugs or invariant violations (`NullPointerException`, `IndexOutOfBoundsException`) that do not require mandatory compile-time handling.

### Q8: What does the `static` keyword mean? Why shouldn't your data list be `static` in a manager?
- **Answer:** `static` binds a field or method to the class itself rather than individual instances. If a manager's `List<Student>` is made `static`, it becomes a global shared singleton state that cannot be garbage collected, prevents creating multiple isolated managers, and makes unit testing impossible.

### Q9: Why use `StringBuilder` instead of `+` concatenation inside loops?
- **Answer:** In Java, `String` objects are immutable. Concatenating with `+` inside a loop creates a new `String` object in memory on every iteration, causing $O(n^2)$ time overhead and garbage collection thrashing. `StringBuilder` uses a mutable internal buffer with $O(1)$ amortized append operations.

### Q10: What is Runtime Polymorphism and how does the JVM execute it?
- **Answer:** Runtime polymorphism is dynamic method dispatch where an overridden method call (`parentRef.method()`) is resolved at runtime based on the actual object type in the heap rather than the reference type. The JVM uses an internal Virtual Method Table (`vtable`) to look up the concrete method pointer.

### Q11: Why is `try-with-resources` superior to closing streams in `finally`?
- **Answer:** `try-with-resources` automatically closes any resource implementing `AutoCloseable`. It handles suppressed exceptions properly and prevents file handle leaks on Windows even when unexpected exceptions occur during read/write.

### Q12: Why should all entity fields be `private`?
- **Answer:** To enforce encapsulation. Direct access to fields allows external code to corrupt internal invariants (e.g., setting `score = -5.0`). Private fields force mutation through getters/setters where validation logic can guard object integrity.

### Q13: What is the difference between `throw` and `throws`?
- **Answer:** `throw` is an action keyword used inside a method body to instantiate and trigger an actual exception object (`throw new Exception("error");`). `throws` is a declaration keyword in a method signature indicating that this method may propagate that exception type to its caller.

### Q14: Can a memory leak occur in Java despite Garbage Collection?
- **Answer:** Yes. A logical memory leak occurs when unused objects remain strongly reachable through active references (such as static collections, unclosed streams, or forgotten listener callbacks). The GC cannot free objects that still have references pointing to them.

### Q15: What is the Single Responsibility Principle (SRP) in your project?
- **Answer:** SRP dictates that every class should have only one reason to change. In our project:
  - Model only changes if data attributes change.
  - View only changes if console formatting or menu wording changes.
  - Controller only changes if business calculation or persistence rules change.

---

## 4. Viva Psychological & Defense Tactics

1. **If you don't know the answer immediately:**
   - Never say: *"Em không biết"* (I don't know).
   - Say: *"Về câu hỏi này, theo góc nhìn của em về cấu trúc bộ nhớ và nguyên lý OOP thì... Em có thể demo trên code để thầy/cô thấy cách nó hoạt động không ạ?"*
2. **If the lecturer finds a bug:**
   - Don't defend a broken bug.
   - Say: *"Em cảm ơn thầy/cô đã chỉ ra edge case này. Em hiểu vấn đề ở điều kiện biên rồi ạ, em xin phép fix ngay trong 30 giây."*
3. **During live coding:**
   - **Think aloud.** Explain what you are doing while typing: *"Em đang tạo thêm 1 comparator để sort theo score giảm dần...", "Bây giờ em gọi list.sort()..."*. Lecturers award points for clear thinking even if you make a quick typo.
