# Sprint 6: 3-Tier / MVC Architecture for Passing LAB211

> **Target:** Master package structuring, loose coupling between layers, and preparing clean source trees that pass FPT audit with maximum marks.

---

## 1. Professional Package Structure for LAB211

A standard FPT project should always follow this package hierarchy:

```
src/
├── model/ (or entity/)
│   ├── Candidate.java           # Abstract base entity
│   ├── Experience.java          # Subclass entity
│   ├── Fresher.java             # Subclass entity
│   └── Intern.java              # Subclass entity
├── controller/ (or manager/)
│   └── CandidateManager.java    # Business logic & list operations
├── view/ (or ui/)
│   └── CandidateView.java       # Menu rendering & user prompts
├── utils/
│   └── Validator.java           # Crash-proof input helper
└── Main.java                    # Entry point bootstrap
```

---

## 2. Separation Invariants (Non-Negotiable)

| Layer | Permitted Actions | STRICTLY FORBIDDEN |
| :--- | :--- | :--- |
| **Model / Entity** | Private attributes, getters, setters, constructors, `toString()`, `equals()`, `hashCode()`, `compareTo()`. | `Scanner`, `System.out.println()`, business calculations across multiple entities. |
| **Controller / Manager** | Add, update, delete, search, sort, file persistence, throw custom exceptions. | `System.out.println()`, `Scanner`, prompting the user directly. |
| **View / UI** | Formatting console tables, displaying menus, calling `Validator`, catching exceptions. | Storing data lists, executing raw database/file logic, mutating entities directly. |
| **Main** | Instantiating Manager and View, triggering the main loop. | Writing logic directly inside `main()`. |

---

## 3. The 3-Line `Main.java`

```java
import view.CandidateView;

public class Main {
    public static void main(String[] args) {
        CandidateView view = new CandidateView();
        view.displayMainMenu();
    }
}
```

When a lecturer opens your `Main.java` and sees only 3-5 lines delegating to `view.displayMainMenu()`, you instantly score a positive first impression for architectural discipline!

---

## 4. Pre-Defense Self-Audit Checklist

Before presenting to the lecturer, verify these 5 questions:
1. **Can I change the console language to Vietnamese without touching the Controller?**  
   *(If YES, your View and Controller are properly decoupled).*
2. **Does every class reside in a non-default named package?**  
   *(Default package is an automatic deduction in FPT).*
3. **Are all fields `private`?**  
   *(Encapsulation check).*
4. **Is there any `System.exit(0)` buried inside a method?**  
   *(Remove them! Only exit at the top menu level).*
5. **Does the project compile and run cleanly with `javac` and `java`?**
