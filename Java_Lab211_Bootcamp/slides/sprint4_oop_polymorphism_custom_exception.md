# Sprint 4: OOP Polymorphism & Custom Exception Architecture

> **Target:** Master inheritance hierarchies, polymorphic dispatch, and replace primitive error flags with custom business exceptions.

---

## 1. The 4 Pillars of OOP in LAB211

1. **Encapsulation:**
   - Private fields, public getters and setters.
   - Validation inside setters or constructors ensures the object can never exist in an invalid state.
2. **Inheritance:**
   - Base class (e.g. `Candidate`) extracts common attributes: `id`, `name`, `birthDate`, `address`, `phone`, `email`.
   - Subclasses (`Experience`, `Fresher`, `Intern`) extend `Candidate` and add specific attributes.
   - Reuse constructor via `super(...)`.
3. **Polymorphism:**
   - Store all candidates in a single heterogeneous list: `List<Candidate> candidateList = new ArrayList<>();`.
   - Call `candidate.showInfo()`: runtime dynamically binds to the subclass's overridden implementation without needing ugly `if (c instanceof Fresher)` checks!
4. **Abstraction:**
   - Base class defined as `abstract class Candidate`.
   - Abstract method: `public abstract void showMe();` forcing all children to define their behavior.

```
                  +---------------------------+
                  | abstract class Candidate  |
                  +---------------------------+
                  | - id, name, phone, email  |
                  | + abstract void showMe(); |
                  +---------------------------+
                               ^
         +---------------------+---------------------+
         |                     |                     |
+-----------------+   +-----------------+   +-----------------+
|   Experience    |   |     Fresher     |   |     Intern      |
+-----------------+   +-----------------+   +-----------------+
| - expInYear     |   | - graduationDate|   | - major         |
| - proSkill      |   | - rankOfGrad    |   | - semester      |
+-----------------+   +-----------------+   +-----------------+
```

---

## 2. Custom Business Exceptions

### Why Return Codes (-1, false) Fail
Returning `false` or `null` tells you something went wrong, but hides *why* it went wrong (Was it a duplicate ID? Was the candidate not found? Was the database full?).

### Creating Custom Exception Classes
```java
// Checked Exception: caller must handle or declare throws
public class DuplicateIdException extends Exception {
    public DuplicateIdException(String message) {
        super(message);
    }
}

public class ResourceNotFoundException extends Exception {
    public ResourceNotFoundException(String message) {
        super(message);
    }
}
```

### Throwing in Manager & Catching in View
```java
// Inside CandidateManager:
public void addCandidate(Candidate candidate) throws DuplicateIdException {
    if (findById(candidate.getId()) != null) {
        throw new DuplicateIdException("Candidate ID '" + candidate.getId() + "' already exists!");
    }
    candidateList.add(candidate);
}

// Inside Console View:
try {
    manager.addCandidate(newCandidate);
    System.out.println("Candidate added successfully.");
} catch (DuplicateIdException e) {
    System.err.println("Error: " + e.getMessage());
}
```

---

## 3. Checked vs Unchecked Exceptions
- **Checked (`extends Exception`):** Represent recoverable business failures (invalid file, duplicate record, parsing error). Enforced at compile time.
- **Unchecked (`extends RuntimeException`):** Represent programming bugs or logical preconditions (e.g. `NullPointerException`, `IndexOutOfBoundsException`).

---

## 4. 1-Minute Socratic Check
**Lecturer Question:** *"What happens at runtime when you call `candidate.showMe()` on a `Candidate` reference that points to an `Intern` object?"*  
**Winning Answer:** *"Due to dynamic method dispatch (runtime polymorphism), the JVM inspects the actual object on the heap, sees that it is an instance of `Intern`, and executes `Intern.showMe()`."*
