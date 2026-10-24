# Sprint 0: Java Zero to One - Nhap mon lap trinh Java tu con so 0

> **Muc tieu:** Cung cap kien thuc nen tang cot loi cho nguoi moi bat dau lap trinh Java tu con so 0. Nam chac co che thuc thi, kieu du lieu, toan tu, cau truc dieu khien, vong lap, phuong thuc, mang mot chieu va xu ly chuoi truoc khi buoc vao lap trinh huong doi tuong (OOP) va LAB211.

---

## 1. Cai dat moi truong & Co che chay code Java

### 1.1. JDK, JRE va JVM la gi?

Nguoi moi hoc lap trinh Java can phan biet ro ba thanh phan cot loi:
- **JVM (Java Virtual Machine):** May ao Java chiu trach nhiem thuc thi Bytecode tren tung he dieu hanh cu the (Windows, macOS, Linux). Day la ly do Java co tinh chat *"Write Once, Run Anywhere"* (WORA).
- **JRE (Java Runtime Environment):** Chua JVM va cac thu vien chuan cua Java de chay cac chuong trinh Java da bien dich. JRE danh cho nguoi dung cuoi.
- **JDK (Java Development Kit):** Bo cong cu danh cho lap trinh vien, bao gom JRE, trinh bien dich (`javac`), trinh thuc thi (`java`), trinh dong goi (`jar`) va cac cong cu debug. De hoc lap trinh, ban bat buoc phai cai dat JDK (khuyen nghi JDK 17 LTS hoac JDK 21 LTS).

### 1.2. Cai dat JDK & Cau hinh bien moi truong (JAVA_HOME & PATH)

1. **Tai JDK:**
   - Ban co the tai ban phan phoi chuan nhu Oracle JDK hoac Eclipse Temurin (Adoptium OpenJDK) phien ban 17 LTS hoac 21 LTS tu trang chu.
2. **Thiet lap bien moi truong tren Windows:**
   - Mo `Edit the system environment variables` -> Chon `Environment Variables...`.
   - Tai muc *System variables*, tao bien moi:
     * Variable name: `JAVA_HOME`
     * Variable value: `C:\Program Files\Java\jdk-17` (duong dan den thu muc cai dat JDK cua ban).
   - Chon bien `Path` -> Nhan `Edit` -> Nhan `New` va them: `%JAVA_HOME%\bin`.
3. **Kiem tra cai dat thanh cong tu Terminal:**
   ```powershell
   java -version
   javac -version
   ```
   Neu terminal xuat ra thong tin phien ban (vi du: `openjdk version "17.0.x"` hoac `javac 17.0.x`), ban da cai dat thanh cong.

### 1.3. Huong dan cai dat va su dung IDE: NetBeans, IntelliJ IDEA va VS Code

Lap trinh vien Java chuyen nghiep thuong su dung mot moi truong phat trien tich hop (IDE). Duoi day la 3 IDE pho bien nhat va huong dan thao tac:

#### A. Apache NetBeans (Chuan thi cu & phong lab tai FPT University)
- **Dac diem:** NetBeans la cong cu truyen thong duoc su dung rong rai trong cac mon hoc PRO192 va LAB211 tai FPT. NetBeans ho tro tao du an Java Ant rat truc quan, quan ly package ro rang va khong can cau hinh phuc tap.
- **Cach tao project moi:**
  1. Mo NetBeans -> Vao menu `File` -> `New Project...`.
  2. Chon danh muc `Java with Ant` -> Chon `Java Application` -> Nhan `Next`.
  3. Dat ten Project Name (vi du: `Java_Sprint00`) va chon thu muc luu tru.
  4. Nhan `Finish` de tao du an.
- **Cach tao Class va Package:**
  - Chuot phai vao `Source Packages` -> `New` -> `Java Package` (vi du: `day01`).
  - Chuot phai vao package vua tao -> `New` -> `Java Class` (vi du: `Main`).
- **Phim tat "than thanh" trong NetBeans:**
  * `psvm` + phím `Tab`: Tu dong sinh ra ham `public static void main(String[] args)`.
  * `sout` + phím `Tab`: Tu dong sinh ra `System.out.println()`.
  * `Shift + F6`: Chay truc tiep file `.java` dang mo (Run File).
  * `Alt + Shift + F`: Tu dong format/can chinh code ngay ngan.

#### B. IntelliJ IDEA (Community Edition - Chuan Enterprise hien dai)
- **Dac diem:** Duoc danh gia la IDE manh me va thong minh nhat hien nay cho ngon ngu Java, duoc su dung pho bien tai cac cong ty cong nghe lon. Phien ban Community Edition hoan toan mien phi.
- **Cach tao project moi:**
  1. Mo IntelliJ -> Chon `New Project`.
  2. Dat ten du an, chon Location, tai muc `Language` chon `Java`, Build system chon `IntelliJ` (hoac `Maven`).
  3. Muc `JDK`: Chon JDK 17 hoac 21 da cai tren may (hoac IntelliJ co the tu tai truc tiep).
  4. Nhan `Create`.
- **Phim tat co ban trong IntelliJ:**
  * `main` hoac `psvm` + `Enter`: Sinh ham `main`.
  * `sout` + `Enter`: Sinh `System.out.println()`.
  * `Ctrl + Alt + L`: Tu dong format code.
  * `Shift + F10` hoac nut xanh tam giac o dau dong `main`: Chay chuong trinh.

#### C. Visual Studio Code (VS Code - Nhe & Da nang)
- **Dac diem:** Trinh bien tap ma nguon sieu nhe, khoi dong nhanh, phu hop cho may cau hinh vua phai.
- **Cach thiet lap cho Java:**
  1. Cai dat extension **"Extension Pack for Java"** do Microsoft phat hanh tu VS Code Marketplace (bao gom Language Support, Debugger, Test Runner, Project Manager).
  2. Mo thu muc chua code Java (`File -> Open Folder...`).
  3. Tao file `Main.java`, VS Code se tu dong nhan dien va hien thi nut `Run` / `Debug` ngay tren ham `main`.

#### D. Loi khuyen lua chon IDE cho sinh vien LAB211:
- Neu dang theo hoc tren giang duong hoac thi practical exam: **Uu tien su dung NetBeans** de quen tay voi may thi phong Lab.
- Neu muon lam quen voi moi truong lam viec doanh nghiep thuc te: **IntelliJ IDEA Community** la lua chon tot nhat.
- Neu chi muon ghi chep nhanh, doc code hoac go cac bai tap nhe: **VS Code** rat phu hop.

### 1.4. Co che bien dich va thuc thi (Compilation & Execution)

Chuong trinh Java khong duoc bien dich truc tiep thanh ma may (machine code) nhu C/C++, ma trai qua 2 buoc:

```
[Source Code]              [Trinh bien dich]            [Bytecode]              [May ao JVM]             [He dieu hanh]
Program.java     ------>       javac        ------>    Program.class    ------>     java       ------>   Windows / Linux / macOS
(Van ban de doc)                                     (Ma trung gian)           (JIT Compiler)            (Ma may 0101)
```

1. **Buoc bien dich (Compile time):** Lenh `javac Program.java` kiem tra cu phap va bien dich file ma nguon thanh file ma nhi phan trung gian `Program.class` (Bytecode).
2. **Buoc chay (Runtime):** Lenh `java Program` yeu cau JVM nap file `Program.class`, kiem tra tinh an toan va chuyen thanh ma may de phan cung may tinh thuc thi.

### 1.5. Chuong trinh Java dau tien & Giai nghia ham `main`

Tao file `HelloWorld.java`:

```java
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

**Giai ma tung thanh phan:**
- `public class HelloWorld`: Khai bao mot lop (class) co ten `HelloWorld`. Quy tac bat bien: **Ten file phai trung khop 100% voi ten public class** (ke ca chu hoa va chu thuong).
- `public`: Muc do truy cap cong khai, cho phep JVM truy cap tu ben ngoai de chay chuong trinh.
- `static`: Phuong thuc thuoc ve class, JVM co the goi truc tiep `HelloWorld.main()` ma khong can khoi tao doi tuong (`new HelloWorld()`).
- `void`: Kieu tra ve, ham nay chi thuc thi tac vu va khong tra ve bat ky gia tri nao cho he thong.
- `main`: Ten phuong thuc dac biet duoc JVM mac dinh coi la diem khoi dau (entry point) cua chuong trinh.
- `String[] args`: Tham so dong lenh (command-line arguments), mang chua cac chuoi ky tu duoc truyen tu terminal vao chuong trinh.
- `System.out.println(...)`: In noi dung ra man hinh console va tu dong xuong dong.

### 1.6. Bien dich va chay bang dong lenh (Terminal / Command Prompt)

```powershell
# Buoc 1: Bien dich file .java thanh .class
# Khuyen nghi: Them co -encoding UTF-8 de tranh loi tieng Viet tren Windows
javac -encoding UTF-8 HelloWorld.java

# Buoc 2: Thuc thi Bytecode (chu y khong viet duoi .class)
java HelloWorld
```

**Luu y bieu dien tieng Viet tren Windows CMD / PowerShell:**
Mac dinh tren Windows, CMD/PowerShell su dung bang ma ANSI (CP1252 hoac CP437). De hien thi chuoi tieng Viet khong bi loi font `???`, truoc khi chay lenh Java hay chay lenh:
```powershell
chcp 65001
```
Lenh `chcp 65001` chuyen bang ma console hien tai sang UTF-8.

---

## 2. Bien & Kieu du lieu (Variables & Data Types)

### 2.1. Khai niem bien (Variable)

Bien la mot vung nho trong bo nho RAM duoc dat ten, dung de luu tru gia tri co the thay doi trong qua trinh chuong trinh hoat dong.

Cu phap khai bao:
```java
DataType variableName = initialValue;
```

### 2.2. Hai nhom kieu du lieu trong Java

Java la ngon ngu kieu tinh (statically-typed) va ep kieu chat che (strongly-typed). Moi bien phai duoc khai bao kieu du lieu ro rang truoc khi su dung.

| Nhom | Kieu du lieu | Dung luong | Gia tri mac dinh | Mien gia tri / Vi du |
| :--- | :--- | :--- | :--- | :--- |
| **Primitive** | `byte` | 1 byte | 0 | -128 den 127 |
| | `short` | 2 bytes | 0 | -32,768 den 32,767 |
| | `int` | 4 bytes | 0 | -2 ty den +2 ty (dung cho so nguyen thong thuong) |
| | `long` | 8 bytes | 0L | So nguyen rat lon, phai co hau to `L` (vi du: `10000000000L`) |
| | `float` | 4 bytes | 0.0f | So thuc don, phai co hau to `f` (vi du: `3.14f`) |
| | `double` | 8 bytes | 0.0d | So thuc kep, chuan mac dinh cho so thap phan |
| | `boolean` | 1 bit | `false` | Chi co 2 gia tri: `true` hoac `false` |
| | `char` | 2 bytes | `'\u0000'` | Ky tu Unicode don trong dau nhay don: `'A'`, `'9'`, `'\n'` |
| **Reference** | `String` | Tham chieu | `null` | Chuoi ky tu trong dau nhay kep: `"Hello Java"` |
| | Object / Array | Tham chieu | `null` | Con tro tro vao vung nho doi tuong tren Heap |

### 2.3. Bo nho: Stack vs Heap

- **Primitive Data Types:** Gia tri duoc luu truc tiep trong bo nho **Stack** tai khung ngan xep cua ham dang chay. Thao tac truy xuat cuc nhanh.
- **Reference Data Types:** Bien tham chieu duoc luu tren **Stack**, nhung gia tri do chi la dia chi con tro tro vao doi tuong thuc te duoc cap phat tren **Heap**.

### 2.4. Ep kieu (Type Casting)

1. **Ep kieu ngam dinh (Widening / Implicit Casting):** Tu kieu nho len kieu lon hon, dien ra tu dong, khong bao gio mat du lieu:
   ```java
   int count = 10;
   double price = count; // price co gia tri 10.0 (an toan tuyet doi)
   ```
2. **Ep kieu tuong minh (Narrowing / Explicit Casting):** Tu kieu lon xuong kieu nho hon, lap trinh vien phai xac nhan bang ngoac `(DataType)`, co the gay tran so hoac mat mat phan thap phan:
   ```java
   double gpa = 8.75;
   int roundedGpa = (int) gpa; // roundedGpa co gia tri 8 (phan thap phan .75 bi cat bo)
   ```

**Bay chia so nguyen kinh dien cua nguoi moi hoc:**
```java
int a = 5;
int b = 2;
double result1 = a / b; // result1 = 2.0 (vi a / b la phep chia nguyen, ra 2 truoc khi gan vao double)
double result2 = (double) a / b; // result2 = 2.5 (ep kieu a sang double truoc khi thuc hien phep chia)
```

---

## 3. Toan tu & Bieu thuc (Operators & Expressions)

### 3.1. Toan tu so hoc (Arithmetic Operators)

- Cong tru nhan chia: `+`, `-`, `*`, `/`.
- Chia lay du (Modulo): `%`. Vi du: `10 % 3 = 1`.
- Tang / Giam: `++`, `--`.
  - Tien to (`++x`): Tang truoc, tra ve gia tri sau khi tang.
  - Hau to (`x++`): Tra ve gia tri hien tai truoc, sau do moi tang.

```java
int x = 5;
int y = ++x; // x = 6, y = 6
int z = x++; // z = 6, sau do x tro thanh 7
```

### 3.2. Toan tu so sanh (Relational Operators)

Tra ve kieu `boolean` (`true` hoac `false`):
- So sanh bang: `==` (Chu y: Chi dung cho kieu nguyen thuy primitive!).
- Khac: `!=`.
- Lon hon, nho hon: `>`, `<`, `>=`, `<=`.

### 3.3. Toan tu Logic (Logical Operators)

- `&&` (Logical AND): Tra ve `true` khi ca hai ve deu `true`.
- `||` (Logical OR): Tra ve `true` khi it nhat mot ve la `true`.
- `!` (Logical NOT): Dao nguoc gia tri (`!true` thanh `false`).

**Co che Short-Circuit (Danh gia doan mach):**
- Trong bieu thuc `A && B`, neu `A` la `false`, Java se khong bao gio thuc hien hoac tinh toan ve `B`.
- Trong bieu thuc `A || B`, neu `A` la `true`, Java se khong can danh gia ve `B`.
- Day la co che cuc ky quan trong giup ngan ngua loi `NullPointerException`:
  ```java
  if (text != null && text.length() > 0) {
      // Neu text == null, ve trai la false -> ve phai se khong bao gio chay -> an toan
  }
  ```

---

## 4. Cau truc dieu khien luong (Control Flow)

### 4.1. Cau truc `if - else if - else`

Dung de re nhanh luong thuc thi dua tren dieu kien dung/sai:

```java
int score = 85;

if (score >= 90) {
    System.out.println("Xuat sac");
} else if (score >= 80) {
    System.out.println("Gioi");
} else if (score >= 65) {
    System.out.println("Kha");
} else if (score >= 50) {
    System.out.println("Trung binh");
} else {
    System.out.println("Yeu");
}
```

### 4.2. Cau truc `switch - case`

Dung khi so sanh mot gia tri don le voi tap hop cac gia tri co dinh (ho tro kieu `byte`, `short`, `char`, `int`, `String`, `enum`).

```java
int day = 3;
switch (day) {
    case 1:
        System.out.println("Chu Nhat");
        break;
    case 2:
        System.out.println("Thu Hai");
        break;
    case 3:
        System.out.println("Thu Ba");
        break;
    default:
        System.out.println("Ngay khong hop le");
        break;
}
```

**Quy tac bat bien ve tu khoa `break`:**
Neu bo quen `break`, chuong trinh se tiep tuc thuc thi tat ca cac `case` ben duoi cho den khi gap `break` hoac ket thuc khoi `switch` (hien tuong Fall-through).

---

## 5. Vong lap (Loops)

### 5.1. Vong lap `for`

Dung khi so lan lap duoc xac dinh truoc:

```java
// for (khoi tao; dieu kien lap; buoc nhay)
for (int i = 1; i <= 5; i++) {
    System.out.println("Lan lap thu: " + i);
}
```

### 5.2. Vong lap `while`

Dung khi so lan lap chua biet truoc, kiem tra dieu kien truoc khi thuc thi (Pre-test loop). Neu dieu kien ban dau la `false`, khoi lenh khong chay lan nao.

```java
int count = 1;
while (count <= 5) {
    System.out.println("Count: " + count);
    count++;
}
```

### 5.3. Vong lap `do - while`

Kiem tra dieu kien sau khi thuc thi (Post-test loop). **Khoi lenh ben trong luon luon duoc chay it nhat 1 lan**, bat ke dieu kien dung hay sai.

```java
int choice;
Scanner scanner = new Scanner(System.in);
do {
    System.out.println("1. Tinh tong");
    System.out.println("0. Thoat");
    System.out.print("Nhap lua chon: ");
    choice = scanner.nextInt();
} while (choice != 0);
```
Day la cau truc chuan cho menu console trong toan bo cac bai Lab!

### 5.4. Lenh `break` va `continue`

- `break`: Ngat va thoat lap tuc khoi vong lap gan nhat bao quanh no.
- `continue`: Bo qua phan code con lai cua lan lap hien tai, nhay ngay den lan lap tiep theo.

```java
for (int i = 1; i <= 10; i++) {
    if (i % 2 == 0) {
        continue; // Bo qua so chan, khong in
    }
    if (i > 7) {
        break; // Duyen den 7 thi dung han vong lap
    }
    System.out.print(i + " "); // In ra: 1 3 5 7
}
```

---

## 6. Phuong thuc / Ham (Methods)

### 6.1. Khai niem & Cu phap

Phuong thuc la mot tap hop cac cau lenh duoc gom nhom de thuc hien mot tac vu cu the, giup code gon gang, tai su dung va de bao tri (tuan thu nguyen ly DRY - Don't Repeat Yourself).

Cu phap khai bao:
```java
[access_modifier] [static] returnType methodName(parameterList) {
    // Body code
    return value; // Bat buoc neu returnType khong phai la void
}
```

Vi du phuong thuc tinh tong hai so:
```java
public static int calculateSum(int a, int b) {
    int sum = a + b;
    return sum;
}
```

### 6.2. Co che truyen tham so trong Java: Pass-by-Value

Java **luon luon truyen tham so theo co che Pass-by-Value** (truyen gia tri sao chep):
- Voi bien nguyen thuy (`int`, `double`): Gia tri thuc su duoc copy vao tham so ham. Thay doi tham so ben trong ham khong anh huong den bien ban dau ben ngoai.
- Voi bien tham chieu (Object, Array): Dia chi bo nho cua doi tuong duoc copy. Do do, neu ham thay doi thuoc tinh hoac phan tu ben trong doi tuong, su thay doi se phan chieu ra ngoai; nhung neu gan tham so sang mot doi tuong moi bang `new`, con tro ben ngoai khong he bi thay doi.

### 6.3. Nap chong phuong thuc (Method Overloading)

Nap chong xay ra khi trong cung mot class co nhieu phuong thuc **cung ten** nhung **khac nhau ve danh sach tham so** (khac so luong tham so hoac khac kieu du lieu tham so). Kieu tra ve (`returnType`) khong duoc tinh la tieu chi phan biet nap chong.

```java
public class MathUtil {
    // Overload 1: Tinh tong 2 so nguyen
    public static int add(int a, int b) {
        return a + b;
    }

    // Overload 2: Tinh tong 3 so nguyen
    public static int add(int a, int b, int c) {
        return a + b + c;
    }

    // Overload 3: Tinh tong 2 so thuc
    public static double add(double a, double b) {
        return a + b;
    }
}
```

---

## 7. Mang 1 chieu (Arrays)

### 7.1. Khai niem & Khoi tao

Mang la mot cau truc du lieu luu tru mot tap hop cac phan tu co cung kieu du lieu, nam lien tiep trong bo nho, voi **kich thuoc co dinh (fixed size)** sau khi da cap phat.

```java
// Cach 1: Khai bao va cap phat kich thuoc (cac phan tu mang gia tri mac dinh 0)
int[] numbers = new int[5]; // Mang chua duoc 5 so nguyen, chi so tu 0 den 4

// Cach 2: Khai bao va khoi tao gia tri truc tiep
int[] primes = {2, 3, 5, 7, 11};
```

### 7.2. Duyet mang

```java
int[] arr = {10, 20, 30, 40, 50};

// Cach 1: Dung for truyen thong (can biet chi so index)
for (int i = 0; i < arr.length; i++) {
    System.out.println("Phan tu tai index " + i + " la: " + arr[i]);
}

// Cach 2: Dung for-each (khi chi can doc gia tri, khong can index)
for (int value : arr) {
    System.out.println("Gia tri: " + value);
}
```

### 7.3. Bay ngoai le `ArrayIndexOutOfBoundsException`

Trong Java, chi so mang luon chay tu `0` den `length - 1`.
Neu truy cap phan tu tai chi so am (`arr[-1]`) hoac vuot qua bien (`arr[arr.length]`), JVM se lap tuc nem ra ngoai le `ArrayIndexOutOfBoundsException` va dung chuong trinh.

```java
int[] data = new int[3]; // Chi so hop le: 0, 1, 2
// data[3] = 10; // LOI FATAL: ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3
```

---

## 8. Thao tac chuoi co ban (String Operations)

### 8.1. Ban chat cua `String` trong Java

1. `String` la **Reference Type** (Kieu doi tuong tham chieu), khong phai kieu nguyen thuy.
2. `String` la **Bat bien (Immutable)**: Khi mot doi tuong `String` da duoc tao ra tren bo nho Heap, noi dung cua no khong bao gio co the bi sua doi. Moi phuong thuc bien doi chuoi nhu `trim()`, `toUpperCase()`, `replace()` deu tao ra mot doi tuong `String` moi hoan toan.

### 8.2. So sanh chuoi: `==` vs `.equals()`

Day la sai lam so 1 cua nguoi moi bat dau:
- Toan tu `==`: So sanh **dia chi bo nho** (hai bien co cung tro vao mot vi tri tren RAM hay khong).
- Phuong thuc `.equals()`: So sanh **noi dung chuoi ky tu** ben trong hai doi tuong.

```java
String s1 = new String("FPT");
String s2 = new String("FPT");

System.out.println(s1 == s2);      // FALSE (vi s1 va s2 nam o 2 dia chi o nho Heap khac nhau)
System.out.println(s1.equals(s2));  // TRUE (vi noi dung ky tu ben trong deu la "FPT")
```

**Quy tac bat bien:** Luon su dung `s1.equals(s2)` hoac `s1.equalsIgnoreCase(s2)` khi so sanh chuoi!

### 8.3. Cac phuong thuc String thiet yeu

| Phuong thuc | Y nghia | Vi du | Ket qua |
| :--- | :--- | :--- | :--- |
| `length()` | Lay so luong ky tu | `"Hello".length()` | `5` |
| `charAt(int index)` | Lay ky tu tai chi so | `"Java".charAt(0)` | `'J'` |
| `substring(int start)` | Cat chuoi tu vi tri `start` | `"Laboratory".substring(4)` | `"ratory"` |
| `substring(int start, int end)` | Cat chuoi tu `start` den `end - 1` | `"Laboratory".substring(0, 4)` | `"Labo"` |
| `trim()` | Xoa khoang trang o dau va cuoi chuoi | `"  code  ".trim()` | `"code"` |
| `toUpperCase()` / `toLowerCase()` | Chuyen thanh chu hoa / chu thuong | `"java".toUpperCase()` | `"JAVA"` |
| `contains(CharSequence s)` | Kiem tra chua chuoi con | `"Lab211".contains("211")` | `true` |
| `isEmpty()` | Kiem tra chuoi rong (`length() == 0`) | `"".isEmpty()` | `true` |

---

## 9. 1-Minute Socratic Check

**Cau hoi 1:** *"Tai sao khi so sanh hai bien String nguoi ta khong duoc dung toan tu `==` ma phai dung `.equals()`?"*  
**Tra loi:** `==` so sanh dia chi tham chieu bo nho xem hai bien co tro vao cung mot doi tuong hay khong, con `.equals()` moi thuc su so sanh noi dung ky tu ben trong chuoi. Hai chuoi duoc tao bang `new String(...)` co noi dung giong nhau van se tra ve `false` neu dung `==`.

**Cau hoi 2:** *"Su khac nhau ve co che kiem tra dieu kien giua `while` va `do-while` la gi? Tai sao menu console thuong duoc viet bang `do-while`?"*  
**Tra loi:** `while` kiem tra dieu kien truoc khi chay (co the khong chay lan nao neu dieu kien ban dau false), con `do-while` luon chay khoi lenh it nhat 1 lan roi moi kiem tra dieu kien. Menu can hien thi danh sach chuc nang it nhat 1 lan cho nguoi dung nhin thay va nhap lua chon, nen `do-while` la lua chon toi uu.

**Cau hoi 3:** *"Tai sao lenh `double x = 10;` khong can ep kieu, nhung `int y = 10.5;` lai gay loi bien dich?"*  
**Tra loi:** `double` co kich thuoc 8 bytes rong hon `int` (4 bytes), nen Java tu dong thuc hien widening casting ma khong so mat du lieu. Nguoc lai, gan `double` vao `int` la narrowing casting co nguy co mat mat phan thap phan (.5), nen trinh bien dich bat buoc phai ghi ro `int y = (int) 10.5;` de lap trinh vien xac nhan chu y chap nhan mat du lieu.
