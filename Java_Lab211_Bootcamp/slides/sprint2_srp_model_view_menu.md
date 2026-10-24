# Sprint 2: Single Responsibility Principle (SRP) & Menu Architecture

> **Target:** Eliminate spaghetti code in `main()`, decouple presentation from logic, and structure an interactive console menu according to clean code principles.

---

## 1. The Anti-Pattern: The 500-Line `main()` Method

```java
// BAD: Fails FPT Code Review instantly!
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        ArrayList<Student> list = new ArrayList<>();
        while(true) {
            System.out.println("1. Add\n2. Search\n3. Exit");
            int c = sc.nextInt();
            if (c == 1) {
                // 80 lines of input logic, validation, duplicate checking, and printing here!
            } else if (c == 2) {
                // 50 lines of searching logic and printing here!
            }
        }
    }
}
```

**Why lecturers fail this:**
1. High coupling: Changing the UI forces you to edit data structures.
2. Violates SRP (Single Responsibility Principle): `Main` does input, business logic, validation, and rendering.
3. Untestable: Cannot write automated tests without driving the console menu.

---

## 2. The Clean 3-Part Separation

```
+--------------------------------------------------------------+
| 1. Model / Entity (e.g. Student.java)                        |
|    - Holds state (id, name, score).                          |
|    - Provides getters, setters, toString(), compareTo().     |
|    - NO Scanner, NO System.out.println.                      |
+--------------------------------------------------------------+
                               ^
                               | operates on
+--------------------------------------------------------------+
| 2. Manager / Controller (e.g. StudentManager.java)           |
|    - Owns data collection (List<Student>).                   |
|    - Pure business methods: add(), findById(), remove().     |
|    - Returns results (boolean, Student, List<Student>).      |
|    - NO Scanner, NO System.out.println.                      |
+--------------------------------------------------------------+
                               ^
                               | called by
+--------------------------------------------------------------+
| 3. View / Menu (e.g. Main.java or StudentView.java)          |
|    - Prints menus and prompts user via Validator.            |
|    - Calls Manager methods and renders returned objects.     |
+--------------------------------------------------------------+
```

---

## 3. Standard Console Menu Template

```java
public class Main {
    private static final StudentManager manager = new StudentManager();

    public static void main(String[] args) {
        while (true) {
            printMenu();
            int choice = Validator.getInt("Choose an option: ", "Invalid choice!", 1, 5);
            switch (choice) {
                case 1: handleAddStudent(); break;
                case 2: handleFindStudent(); break;
                case 3: handleUpdateStudent(); break;
                case 4: handleReport(); break;
                case 5:
                    System.out.println("Program terminated. Goodbye!");
                    return;
            }
        }
    }

    private static void printMenu() {
        System.out.println("========= STUDENT MANAGEMENT SYSTEM =========");
        System.out.println("1. Create Student");
        System.out.println("2. Find and Sort");
        System.out.println("3. Update/Delete");
        System.out.println("4. Report");
        System.out.println("5. Exit");
        System.out.println("=============================================");
    }
}
```

---

## 4. 1-Minute Socratic Check
**Lecturer Question:** *"Why should `StudentManager` not call `System.out.println("Student added successfully!")`?"*  
**Winning Answer:** *"A business manager must remain presentation-agnostic. If we later port this system to a Desktop GUI (JavaFX), a Web API (Spring Boot), or write automated JUnit tests, printing directly to console leaks presentation logic and pollutes output streams."*
