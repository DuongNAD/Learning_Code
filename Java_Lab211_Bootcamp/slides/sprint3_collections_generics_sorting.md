# Sprint 3: Java Collections Framework, Generics & Deep Sorting

> **Target:** Master `List<T>`, `ArrayList`, `Map<K, V>`, Generics type safety, and the essential differences between `Comparable<T>` and `Comparator<T>`.

---

## 1. Why `List<T>` Instead of Primitive Arrays?

| Feature | Primitive Array `Student[]` | Collection `ArrayList<Student>` |
| :--- | :--- | :--- |
| **Size** | Fixed at instantiation | Dynamic, grows automatically on `.add()` |
| **Methods** | `.length` only | `.add()`, `.remove()`, `.contains()`, `.sort()` |
| **Memory** | Contiguous memory | Internal dynamically resized array |
| **Safety** | Risk of `ArrayIndexOutOfBounds` | Safe indexing, iterators, generic constraints |

**Golden Rule:** Always declare programming interfaces against abstraction:
```java
List<Student> students = new ArrayList<>(); // GOOD
ArrayList<Student> students = new ArrayList<>(); // Acceptable, but less flexible
```

---

## 2. Searching: Linear vs Key Lookup

### Case 1: Searching by Unique ID (In-Memory List)
```java
public Student findById(String id) {
    for (Student s : students) {
        if (s.getId().equalsIgnoreCase(id)) {
            return s;
        }
    }
    return null; // or Optional<Student>
}
```

### Case 2: Substring Search (Matching Name)
```java
public List<Student> searchByName(String keyword) {
    List<Student> results = new ArrayList<>();
    for (Student s : students) {
        if (s.getName().toLowerCase().contains(keyword.toLowerCase())) {
            results.add(s);
        }
    }
    return results;
}
```

---

## 3. The Core Battle: `Comparable` vs `Comparator`

| Characteristic | `Comparable<T>` | `Comparator<T>` |
| :--- | :--- | :--- |
| **Package** | `java.lang` | `java.util` |
| **Method** | `int compareTo(T other)` | `int compare(T o1, T o2)` |
| **Location** | Implemented **inside** the Model class | Written as a separate class, lambda, or anonymous class |
| **Number of Sorts** | Defines **natural ordering** (only 1 sort strategy) | Multiple custom sort strategies (by name, by date, by price) |
| **Invocation** | `Collections.sort(list)` | `Collections.sort(list, comparator)` or `list.sort(comparator)` |

### Implementing `Comparable<T>` (Natural Order by Name)
```java
public class Student implements Comparable<Student> {
    private String name;
    // ...
    @Override
    public int compareTo(Student other) {
        return this.name.compareToIgnoreCase(other.name);
    }
}
```

### Implementing `Comparator<T>` (Custom / Multi-Field Sorting)
```java
// Sort by Score Descending, then Name Ascending
Comparator<Student> multiSort = (s1, s2) -> {
    int scoreCompare = Double.compare(s2.getScore(), s1.getScore()); // Descending
    if (scoreCompare != 0) {
        return scoreCompare;
    }
    return s1.getName().compareToIgnoreCase(s2.getName()); // Ascending
};
students.sort(multiSort);
```

---

## 4. 1-Minute Socratic Check
**Lecturer Question:** *"If `s1.compareTo(s2)` returns a positive integer (> 0), what does it mean?"*  
**Winning Answer:** *"It means `s1` is considered greater than `s2` in the sorting sequence, and in ascending sort, `s1` will appear after `s2`."*
