# Sprint 1: Scanner Buffer Trap & Crash-Proof Console Input

> **Target:** Master console input handling, eliminate all `InputMismatchException` crashes, and solve the infamous Scanner buffer trap.

---

## 1. The Notorious Scanner Buffer Trap

### The Bug
```java
Scanner sc = new Scanner(System.in);
System.out.print("Enter age: ");
int age = sc.nextInt(); // User types 20 and hits ENTER ('\n')
// sc.nextInt() consumes '20', leaving '\n' in the input buffer!

System.out.print("Enter name: ");
String name = sc.nextLine(); // Reads the leftover '\n' immediately!
// Result: name is empty "", user was never allowed to type!
```

### The Root Cause
- Primitive scanner methods (`nextInt()`, `nextDouble()`, `next()`) only read tokens up to the whitespace/newline.
- They leave the trailing newline character (`\r\n` or `\n`) sitting inside the input buffer.
- The subsequent `nextLine()` consumes this leftover newline and terminates instantly.

### The Golden Solution
**Never use `nextInt()`, `nextDouble()`, or `next()`.**  
Instead, read every single input line as a `String` using `sc.nextLine().trim()`, then parse manually!

```java
int age = Integer.parseInt(sc.nextLine().trim());
```

---

## 2. The Universal Crash-Proof Input Loop

When a user enters text instead of a number, `Integer.parseInt()` throws `NumberFormatException`.  
We wrap it in a `while (true)` loop with `try-catch`:

```java
public static int getInt(String prompt, String errorMsg, int min, int max) {
    while (true) {
        System.out.print(prompt);
        String input = scanner.nextLine().trim();
        try {
            int value = Integer.parseInt(input);
            if (value >= min && value <= max) {
                return value;
            }
            System.err.println("Value must be between " + min + " and " + max + ".");
        } catch (NumberFormatException e) {
            System.err.println(errorMsg);
        }
    }
}
```

---

## 3. Sprint Checklist & Invariants

- [ ] Every user prompt is handled through a centralized `Validator` utility.
- [ ] No raw `sc.nextInt()` or `sc.nextDouble()` calls exist anywhere in the project.
- [ ] Inputs are trimmed with `.trim()` to remove accidental leading/trailing spaces.
- [ ] Range bounds `[min, max]` are strictly enforced.
- [ ] Error messages are descriptive and inform the user what went wrong.

---

## 4. 1-Minute Socratic Check
**Lecturer Question:** *"Why didn't you just call `sc.nextLine()` after `sc.nextInt()` to flush the buffer?"*  
**Winning Answer:** *"Flushing with an extra `nextLine()` is fragile. If the user accidentally typed multiple tokens or trailing spaces on the same line, the buffer state becomes unpredictable. Parsing from `nextLine().trim()` guarantees a clean 1-to-1 mapping between user console lines and program variables."*
