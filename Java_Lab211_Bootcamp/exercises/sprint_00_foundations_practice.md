# Sprint 0: Bai tap thuc hanh nhap mon Java (Zero to One Practice)

> **Mung ban den voi the gioi lap trinh Java!**  
> Tai lieu nay gom 5 bai tap duoc thiet ke tu de den vua, giup ban tu tay go code (hand-coding), hieu ro ban chat tung dong lenh va xay dung tu duy thuat toan vung chac truoc khi buoc vao lap trinh huong doi tuong (OOP) va cac bai Lab211 phuc tap.

---

## Bai 0.1: May tinh phan loai hoc luc (Bien, Toan tu, if - else)

### 1. De bai & Yeu cau
Viet chuong trinh nhap vao 3 dau diem cua mot sinh vien:
- Diem chuyen can (Attendance): trong so 10% (he so 0.1)
- Diem bai tap thuc hanh Lab (Lab Practical): trong so 30% (he so 0.3)
- Diem thi ket thuc mon (Final Exam): trong so 60% (he so 0.6)

**Yeu cau xu ly:**
1. Kiem tra tinh hop le: Ca 3 dau diem phai nam trong thang diem tu `0.0` den `10.0`. Neu co diem nam ngoai khoang nay, thong bao loi va dung chuong trinh.
2. Tinh diem trung binh tong ket (GPA) theo cong thuc:  
   `GPA = (Attendance * 0.1) + (Lab * 0.3) + (FinalExam * 0.6)`
3. Phap phan loai hoc luc theo quy che dai hoc:
   - Neu `FinalExam < 4.0`: Xep loai **"Truot mon (Diem liet Final Exam < 4.0)"** (bat ke GPA tong ket la bao nhieu).
   - Nguoc lai, xet theo GPA tong ket:
     - `GPA >= 8.5`: **Xuat sac**
     - `GPA >= 8.0`: **Gioi**
     - `GPA >= 6.5`: **Kha**
     - `GPA >= 5.0`: **Trung binh**
     - `GPA < 5.0`: **Yeu (Hoc lai)**

---

### 2. Mo hinh tu duy & Thuat toan
1. **Khai bao bien:** Dung kieu `double` vi diem so co the la so thap phan (vi du `7.5`, `8.25`).
2. **Kiem tra bien (Boundary Validation):** Su dung toan tu logic `||` de phat hien bat ky diem nao nho hon 0 hoac lon hon 10.
3. **Thu tu dieu kien (Precedence):** Luon kiem tra dieu kien diem liet truoc (`FinalExam < 4.0`). Sau do moi xet nhanh GPA giam dan tu cao xuong thap (`8.5 -> 8.0 -> 6.5 -> 5.0`). Dieu nay giup tranh viet cac bieu thuc phuc tap nhu `score >= 6.5 && score < 8.0`.

---

### 3. Code mau hoan chinh (Runnable Java Code)

```java
import java.util.Scanner;

public class GradeCalculator {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // Buoc 1: Nhap du lieu dau vao
        System.out.print("Nhap diem chuyen can (10%): ");
        double attendance = scanner.nextDouble();

        System.out.print("Nhap diem bai tap Lab (30%): ");
        double lab = scanner.nextDouble();

        System.out.print("Nhap diem thi cuoi ky (60%): ");
        double exam = scanner.nextDouble();

        // Buoc 2: Kiem tra tinh hop le cua thang diem [0, 10]
        if (attendance < 0 || attendance > 10 || lab < 0 || lab > 10 || exam < 0 || exam > 10) {
            System.out.println("Loi: Tat ca cac dau diem phai nam trong khoang tu 0.0 den 10.0!");
            return; // Ket thuc som chuong trinh
        }

        // Buoc 3: Tinh diem trung binh tich luy (Lam tron 2 chu so thap phan de tranh sai so IEEE 754)
        double rawGpa = (attendance * 0.1) + (lab * 0.3) + (exam * 0.6);
        double gpa = Math.round(rawGpa * 100.0) / 100.0;

        // Buoc 4: Xep loai hoc luc
        String rank;
        if (exam < 4.0) {
            rank = "Truot mon (Diem liet Final Exam < 4.0)";
        } else if (gpa >= 8.5) {
            rank = "Xuat sac";
        } else if (gpa >= 8.0) {
            rank = "Gioi";
        } else if (gpa >= 6.5) {
            rank = "Kha";
        } else if (gpa >= 5.0) {
            rank = "Trung binh";
        } else {
            rank = "Yeu (Hoc lai)";
        }

        // Buoc 5: Xuat ket qua ra man hinh
        System.out.println("------------------------------------");
        System.out.printf("Diem tong ket (GPA): %.2f\n", gpa);
        System.out.println("Xep loai hoc luc: " + rank);
    }
}
```

---

### 4. Giai thich chi tiet tung dong
- `double attendance = scanner.nextDouble();`: Doc so thuc dau phay dong tu ban phim gan vao bien `attendance`.
- `if (attendance < 0 || attendance > 10 ...)`: Su dung toan tu `||` (OR). Chi can 1 trong cac bien khong hop le thi toan bo bieu thuc tra ve `true`.
- `double gpa = Math.round(rawGpa * 100.0) / 100.0;`: Nhan 100, lam tron so nguyen gan nhat bang `Math.round()`, sau do chia 100.0 de lay lai 2 chu so thap phan chuan xac.
- `return;`: Lenh `return` trong ham `void main` co tac dung ngat va thoat chuong trinh ngay lap tuc, khong cho chay xuong cac dong tinh toan ben duoi.
- `System.out.printf("Diem tong ket (GPA): %.2f\n", gpa);`: Dinh dang in so thuc lam tron dung 2 chu so sau dau phay (`%.2f`).

---

### 5. Bay loi thuong gap
- **Bay 1: Dung `int` thay vi `double`.** Neu khai bao `int attendance`, ban khong the nhap diem le nhu `8.5`.
- **Bay 2: Kiem tra nguoc thu tu if-else.** Neu kiem tra `gpa >= 5.0` truoc `gpa >= 8.5`, sinh vien duoc 9.0 se bi xep loai "Trung binh" vi dieu kien `>= 5.0` dung truoc!
- **Bay 3: Sai so phep tinh so thuc IEEE 754.** Trong may tinh, phep tinh `8.0 * 0.1 + 6.0 * 0.3 + 9.0 * 0.6` khong ra dung `8.0` ma ra `7.999999999999999` do bieu dien nhi phan. Neu so sanh truc tiep `gpa >= 8.0`, sinh vien se bi xep loai oan xuong "Kha"! Do do, can lam tron 2 chu so thap phan bang `Math.round()` truoc khi so sanh.

---

## Bai 0.2: In bang cuu chuong & Ve tam giac sao (Vong lap for long nhau)

### 1. De bai & Yeu cau
1. **Phan A - Bang cuu chuong:** In bang cuu chuong tu 2 den 9 ra man hinh theo dang cac cot ngay ngan, de nhin.
2. **Phan B - Ve tam giac sao:** Nhap vao chieu cao $N$ ($N \ge 2$). In ra 2 mau tam giac:
   - Mẫu 1: Tam giac vuong goc duoi ben trai.
   - Mẫu 2: Tam giac can (tam giac kim tu thap) doi xung qua truc giua.

Vi du voi $N = 4$:
```
Mau 1: Tam giac vuong         Mau 2: Tam giac can
*                                   *
* *                                ***
* * *                             *****
* * * *                          *******
```

---

### 2. Mo hinh tu duy & Thuat toan
1. **Vong lap long nhau (Nested Loops):**
   - Vong lap ngoai (Outer loop) voi bien $i$ quan ly **dong** (hang ngang).
   - Vong lap trong (Inner loop) voi bien $j$ quan ly **cot** (ky tu in tren moi dong).
2. **Phan tich quy luat tam giac can:**
   - Dong thu $i$ (chay tu $1$ den $N$):
     - So khoang trang can in truoc: $N - i$ khoang trang.
     - So dau sao `*` can in: $2 \times i - 1$ dau sao.

---

### 3. Code mau hoan chinh (Runnable Java Code)

```java
import java.util.Scanner;

public class MultiplicationAndPattern {
    public static void main(String[] args) {
        // PHAN A: In bang cuu chuong tu 2 den 9
        System.out.println("=== BANG CUU CHUONG TU 2 DEN 9 ===");
        for (int i = 1; i <= 10; i++) {
            for (int j = 2; j <= 9; j++) {
                // In tung phep tinh, can deu 14 khoang trong moi phep tinh
                System.out.printf("%d x %2d = %2d\t", j, i, (j * i));
            }
            System.out.println(); // Xuong dong sau khi in xong 1 hang
        }

        System.out.println("\n-----------------------------------------------\n");

        // PHAN B: Ve hinh tam giac sao
        Scanner scanner = new Scanner(System.in);
        System.out.print("Nhap chieu cao tam giac N (N >= 2): ");
        int n = scanner.nextInt();

        if (n < 2) {
            System.out.println("Chieu cao N phai toi thieu la 2!");
            return;
        }

        // Mau 1: Tam giac vuong
        System.out.println("\n=== MAU 1: TAM GIAC VUONG ===");
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {
                System.out.print("* ");
            }
            System.out.println();
        }

        // Mau 2: Tam giac can doi xung
        System.out.println("\n=== MAU 2: TAM GIAC CAN ===");
        for (int i = 1; i <= n; i++) {
            // In khoang trang can le trai: n - i khoang trang
            for (int s = 1; s <= n - i; s++) {
                System.out.print(" ");
            }
            // In cac dau sao: 2 * i - 1 dau sao
            for (int star = 1; star <= (2 * i - 1); star++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
```

---

### 4. Giai thich chi tiet tung dong
- `for (int j = 2; j <= 9; j++)`: Vong lap chay qua cac cot bang nhan tu 2 den 9.
- `System.out.printf("%d x %2d = %2d\t", j, i, (j * i));`: Dinh dang `%2d` giu cho cac chu so thang cot nhau (vi du so 2 duoc them khoang trang thanh `" 2"` de thang cot voi `"10"`). `\t` la ky tu Tab de cach deu cac cot.
- `System.out.println();`: Xuong dong sau khi vong lap con ket thuc.
- `for (int s = 1; s <= n - i; s++)`: Khi $i=1$, in $n - 1$ khoang trang; khi $i=n$, in $0$ khoang trang.

---

### 5. Bay loi thuong gap
- **Bay 1: Nhap lan giua `print` va `println`.** Goi `println` trong vong lap con se lam moi dau sao bi xuong 1 dong, pha vo cau truc hinh.
- **Bay 2: Sai cong thuc so dau sao tam giac can.** Neu dung `star <= i`, ban chi duoc tam giac vuong bi day sang phai thay vi tam giac can.

---

## Bai 0.3: Tim min/max va dem so chan trong mang (Thao tac mang 1 chieu)

### 1. De bai & Yeu cau
Viet chuong trinh quan ly mot mang so nguyen gom $N$ phan tu:
1. Nhap so nguyen duong $N$ ($N > 0$) va nhap gia tri cho tung phan tu trong mang.
2. In ra mang vua nhap tren mot dong ngang.
3. Tim va in ra:
   - Gia tri nho nhat (Min) va chi so vi tri dau tien cua no trong mang.
   - Gia tri lon nhat (Max) va chi so vi tri dau tien cua no trong mang.
4. Dem xem co bao nhieu so chan trong mang va tinh trung binh cong cac so chan do (chu y xu ly truong hop mang khong co so chan nao).

---

### 2. Mo hinh tu duy & Thuat toan
1. **Khoi tao Min/Max:** **Tuyet doi khong** khoi tao `min = 0` hoac `max = 0` vi neu mang toan so am hoac toan so duong thi ket qua se sai. Luon khoi tao:
   ```java
   int min = arr[0];
   int max = arr[0];
   int minIndex = 0;
   int maxIndex = 0;
   ```
2. **Kiem tra so chan:** Su dung toan tu chia lay du: `arr[i] % 2 == 0`.
3. **Phong ngua chia cho 0:** Neu `evenCount == 0`, khong thuc hien phep chia `evenSum / evenCount` vi se gay ket qua sai hoac ngoai le.

---

### 3. Code mau hoan chinh (Runnable Java Code)

```java
import java.util.Scanner;

public class ArrayAnalysis {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // Buoc 1: Nhap kich thuoc mang N
        System.out.print("Nhap so luong phan tu N (N > 0): ");
        int n = scanner.nextInt();

        if (n <= 0) {
            System.out.println("Loi: So luong phan tu mang phai lon hon 0!");
            return;
        }

        // Buoc 2: Cap phat bo nho va nhap tung phan tu
        int[] numbers = new int[n];
        for (int i = 0; i < n; i++) {
            System.out.print("Nhap phan tu [" + i + "]: ");
            numbers[i] = scanner.nextInt();
        }

        // Buoc 3: Hien thi mang
        System.out.print("\nMang vua nhap: [");
        for (int i = 0; i < numbers.length; i++) {
            System.out.print(numbers[i]);
            if (i < numbers.length - 1) {
                System.out.print(", ");
            }
        }
        System.out.println("]");

        // Buoc 4: Thuat toan tim Min, Max va phan tich so chan
        int min = numbers[0];
        int max = numbers[0];
        int minIndex = 0;
        int maxIndex = 0;

        int evenCount = 0;
        long evenSum = 0; // Dung kieu long de phong ngua tran so nguyen 32-bit khi tong cac so chan rat lon

        for (int i = 0; i < numbers.length; i++) {
            // Cap nhat Min (giu chi so dau tien neu gap gia tri bang nhau)
            if (numbers[i] < min) {
                min = numbers[i];
                minIndex = i;
            }
            // Cap nhat Max (giu chi so dau tien neu gap gia tri bang nhau)
            if (numbers[i] > max) {
                max = numbers[i];
                maxIndex = i;
            }
            // Kiem tra so chan
            if (numbers[i] % 2 == 0) {
                evenCount++;
                evenSum += numbers[i];
            }
        }

        // Buoc 5: Xuat ket qua phan tich
        System.out.println("\n=== KET QUA PHAN TICH MANG ===");
        System.out.println("Gia tri nho nhat (Min): " + min + " tai vi tri index [" + minIndex + "]");
        System.out.println("Gia tri lon nhat (Max): " + max + " tai vi tri index [" + maxIndex + "]");
        System.out.println("So luong phan tu chan: " + evenCount);

        if (evenCount > 0) {
            double evenAverage = (double) evenSum / evenCount;
            System.out.printf("Trung binh cong cac phan tu chan: %.2f\n", evenAverage);
        } else {
            System.out.println("Khong co phan tu chan nao trong mang de tinh trung binh cong.");
        }
    }
}
```

---

### 4. Giai thich chi tiet tung dong
- `int[] numbers = new int[n];`: Xin cap phat mot khoi bo nho Heap chua duoc $n$ so nguyen 32-bit.
- `if (i < numbers.length - 1)`: Giup in dau phay va khoang trang ngan cach giua cac phan tu, nhung khong de thua dau phay o phan tu cuoi cung.
- `long evenSum = 0;`: Khai bao bien tich luy tong bang `long` (64-bit) de tranh tran so khi cong nhieu phan tu gia tri lon.
- `double evenAverage = (double) evenSum / evenCount;`: Ep kieu `(double)` len `evenSum` truoc khi chia de giu lai phan le thap phan.

---

### 5. Bay loi thuong gap
- **Bay 1: Tran chi so mang `numbers[numbers.length]`.** Chi so mang trong Java bat dau tu `0` den `n - 1`. Truoc khi truy xuat `numbers[i]`, luon dam bao $0 \le i < n$.
- **Bay 2: Khoi tao `min = 0`.** Neu mang chi chua `{5, 9, 12}`, ket qua min se bi sai thanh `0` mac du trong mang khong he co so 0!
- **Bay 3: Tran so nguyen khi tinh tong (Integer Overflow).** Neu dung `int evenSum = 0;` va mang chua cac so lon nhu `1500000000` va `1000000000`, tong se vuot qua $2^{31}-1$ gay tran sang so am, dan den tinh trung binh cong ra ket qua am vo ly! Luon dung `long` cho cac bien tich luy tong.

---

## Bai 0.4: Chuan hoa ho ten nguoi dung (String Methods & Xu ly chuoi)

### 1. De bai & Yeu cau
Khi nguoi dung nhap ho ten vao he thong, ho thuong go loi nhu:
- Du thua khoang trang o dau hoac cuoi chuoi.
- Go nhieu khoang trang lien tiep giua cac tu.
- Chu hoa chu thuong hon loan (vi du: `"  ngUYeN   vAn   tUAn  "`).

**Yeu cau:** Viet chuong trinh nhap vao mot chuoi ho ten bat ky, sau do chuan hoa thanh chuoi chuan:
- Khong con khoang trang thua o dau, cuoi hoac giua cac tu.
- Chu cai dau tien cua moi tu phai viet hoa, tat ca cac chu cai con lai cua tu do phai viet thuong.
- Vi du: Dau vao `"  ngUYeN   vAn   tUAn  "` -> Dau ra: `"Nguyen Van Tuan"`.

---

### 2. Mo hinh tu duy & Thuat toan
1. **Xoa khoang trang dau cuoi:** Dung phuong thuc `.trim()`.
2. **Kiem tra chuoi rong:** Neu sau khi `.trim()` chuoi tro thanh `""`, bao loi chuoi rong.
3. **Tach tu (Splitting):** Dung phuong thuc `.split("\\s+")` de tach chuoi theo 1 hoac nhieu khoang trang bat ky.
4. **Chuan hoa tung tu:**
   - Ky tu dau (`charAt(0)`): Chuyen thanh chu hoa bang `Character.toUpperCase(...)`.
   - Phan con lai (`substring(1)`): Chuyen thanh chu thuong bang `.toLowerCase()`.
5. **Ghep chuoi (Rebuilding):** Dung `StringBuilder` de ghep cac tu da chuan hoa kem 1 khoang trang o giua.

---

### 3. Code mau hoan chinh (Runnable Java Code)

```java
import java.util.Scanner;

public class NameNormalizer {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Nhap vao ho va ten can chuan hoa: ");
        String rawInput = scanner.nextLine();

        // Buoc 1: Thay the khoang trang khong ngat (\u00A0) va cat bo khoang trang thua o hai dau
        String trimmedInput = rawInput.replace('\u00A0', ' ').trim();

        // Buoc 2: Kiem tra truong hop chuoi rong
        if (trimmedInput.isEmpty()) {
            System.out.println("Loi: Chuoi ho ten khong duoc de trong!");
            return;
        }

        // Buoc 3: Tach chuoi thanh cac tu don bang regex \\s+ (mot hoac nhieu khoang trang)
        String[] words = trimmedInput.split("\\s+");

        // Buoc 4: Chuan hoa tung tu va ghep lai
        StringBuilder result = new StringBuilder();

        for (int i = 0; i < words.length; i++) {
            String word = words[i];
            if (word.isEmpty()) {
                continue; // Bo qua neu gap phan tu rong phong ngua
            }

            // Neu da co tu truoc do trong ket qua, them 1 dau cach ngan cach
            if (result.length() > 0) {
                result.append(" ");
            }

            // Lay ky tu dau viet hoa
            char firstChar = Character.toUpperCase(word.charAt(0));

            // Lay cac ky tu con lai viet thuong (neu tu co do dai > 1)
            String restChars = "";
            if (word.length() > 1) {
                restChars = word.substring(1).toLowerCase();
            }

            // Ghep tu hoan chinh vao ket qua
            result.append(firstChar).append(restChars);
        }

        // Buoc 5: In ket qua ra man hinh
        System.out.println("----------------------------------------------");
        System.out.println("Chuoi goc:      \"" + rawInput + "\"");
        System.out.println("Chuoi chuan hoa: \"" + result.toString() + "\"");
    }
}
```

---

### 4. Giai thich chi tiet tung dong
- `rawInput.replace('\u00A0', ' ').trim()`: Loai bo khoang trang khong ngat (non-breaking space) sinh ra khi copy paste tu web/chat, sau do loai bo khoang trang binh thuong o hai dau.
- `trimmedInput.split("\\s+")`: Ky hieu `\\s+` la mot Regular Expression (Regex). `\\s` dai dien cho khoang trang (space, tab, newline), dau `+` dai dien cho "1 hoac nhieu lan xuat hien". Lenh nay tu dong gom nhom cac khoang trang lien tiep thanh 1 diem chia.
- `if (result.length() > 0) result.append(" ");`: Cach them khoang trang toi uu, dam bao giua cac tu co dung 1 dau cach ma khong bao gio bi thua dau cach o cuoi chuoi.
- `StringBuilder`: Mot class trong Java ho tro ghep noi chuoi toi uu bo nho, tranh tao ra hang loat doi tuong `String` rac nhu phep cong chuoi `+` truyen thong.
- `word.substring(1)`: Cat chuoi bat dau tu index 1 den het chuoi.

---

### 5. Bay loi thuong gap
- **Bay 1: Dung `word.substring(1)` tren tu co dung 1 ky tu.** Khi tu chi co 1 ky tu (vi du chu `"A"` trong ten), `word.substring(1)` se tra ve chuoi rong `""`. Can chu y kiem tra do dai de tranh hieu sai.
- **Bay 2: Dung `.split(" ")` thay vi `.split("\\s+")`.** Neu dung 1 dau cach don le, khi nguoi dung go 3 dau cach lien tiep, ket qua se bi chua cac phan tu rong `""` trong mang `words`!
- **Bay 3: Khoang trang khong ngat `\u00A0` (Non-breaking space).** Khi sao chep ho ten tu trang web hoac Facebook, ky tu space thuong la ma `\u00A0` (ASCII 160) chu khong phai dau cach thong thuong (ASCII 32). Ham `.trim()` tieu chuan khong the cat bo ky tu nay, khien chuong trinh phan tich sai tu neu khong replace truoc.

---

## Bai 0.5: Menu may tinh bo tui da nang lap lai lien tuc (do - while & switch - case)

### 1. De bai & Yeu cau
Xay dung mot ung dung Console may tinh bo tui don gian voi menu lua chon:
```
================ MAY TINH BO TUI ================
1. Phep cong (a + b)
2. Phep tru (a - b)
3. Phep nhan (a * b)
4. Phep chia (a / b)
5. Phep luy thua (a^b)
0. Thoat chuong trinh
=================================================
```

**Yeu cau xu ly:**
1. Chuong trinh phai su dung vong lap `do - while` de menu duoc hien thi lap di lap lai cho den khi nguoi dung chon `0`.
2. Khi nguoi dung chon 1 den 5: Yeu cau nhap 2 so thuc $a$ va $b$, thuc hien phep tinh va in ket qua.
3. Rieng voi phep chia (lua chon 4): Phai kiem tra dieu kien $b \ne 0$. Neu $b = 0$, bao loi "Khong the chia cho 0!".
4. Voi lua chon 5: Su dung ham `Math.pow(a, b)` de tinh luy thua.
5. Neu nguoi dung nhap so khac ngoai khoang `0` den `5`, dung `default` trong `switch-case` de thong bao lua chon khong hop le.

---

### 2. Mo hinh tu duy & Thuat toan
1. **Cau truc chuong trinh:**
   - Vong lap `do-while(choice != 0)` bao quanh toan bo chuong trinh.
   - `switch(choice)` re nhanh xu ly tung chuc nang.
2. **Kiem tra chia cho 0:** Trong toan hoc va lap trinh, phep chia so thuc cho 0.0 trong Java se tra ve `Infinity` thay vi crash, nhung ve mat logic nghiep vu ta phai chan lai va thong bao cho nguoi dung.

---

### 3. Code mau hoan chinh (Runnable Java Code)

```java
import java.util.Scanner;

public class CalculatorMenu {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        int choice;

        do {
            // Buoc 1: Hien thi Menu
            System.out.println("\n================ MAY TINH BO TUI ================");
            System.out.println("1. Phep cong (a + b)");
            System.out.println("2. Phep tru (a - b)");
            System.out.println("3. Phep nhan (a * b)");
            System.out.println("4. Phep chia (a / b)");
            System.out.println("5. Phep luy thua (a^b)");
            System.out.println("0. Thoat chuong trinh");
            System.out.println("=================================================");
            System.out.print("Nhap lua chon cua ban (0 - 5): ");

            choice = scanner.nextInt();

            // Buoc 2: Xu ly lua chon bang switch-case
            switch (choice) {
                case 1: {
                    System.out.print("Nhap so a: ");
                    double a = scanner.nextDouble();
                    System.out.print("Nhap so b: ");
                    double b = scanner.nextDouble();
                    double result = a + b;
                    System.out.printf("Ket qua: %.2f + %.2f = %.2f\n", a, b, result);
                    break;
                }
                case 2: {
                    System.out.print("Nhap so a: ");
                    double a = scanner.nextDouble();
                    System.out.print("Nhap so b: ");
                    double b = scanner.nextDouble();
                    double result = a - b;
                    System.out.printf("Ket qua: %.2f - %.2f = %.2f\n", a, b, result);
                    break;
                }
                case 3: {
                    System.out.print("Nhap so a: ");
                    double a = scanner.nextDouble();
                    System.out.print("Nhap so b: ");
                    double b = scanner.nextDouble();
                    double result = a * b;
                    System.out.printf("Ket qua: %.2f * %.2f = %.2f\n", a, b, result);
                    break;
                }
                case 4: {
                    System.out.print("Nhap so a: ");
                    double a = scanner.nextDouble();
                    System.out.print("Nhap so b: ");
                    double b = scanner.nextDouble();
                    if (b == 0) {
                        System.out.println("Loi: Mau so b khong the bang 0!");
                    } else {
                        double result = a / b;
                        System.out.printf("Ket qua: %.2f / %.2f = %.2f\n", a, b, result);
                    }
                    break;
                }
                case 5: {
                    System.out.print("Nhap co so a: ");
                    double a = scanner.nextDouble();
                    System.out.print("Nhap so mu b: ");
                    double b = scanner.nextDouble();
                    double result = Math.pow(a, b);
                    System.out.printf("Ket qua: %.2f ^ %.2f = %.2f\n", a, b, result);
                    break;
                }
                case 0:
                    System.out.println("Cam on ban da su dung chuong trinh. Tam biet!");
                    break;
                default:
                    System.out.println("Loi: Lua chon khong hop le! Vui long nhap tu 0 den 5.");
                    break;
            }

        } while (choice != 0);
    }
}
```

---

### 4. Giai thich chi tiet tung dong
- `do { ... } while (choice != 0);`: Dam bao menu duoc in it nhat 1 lan. Sau moi lan thuc hien xong phep tinh, chuong trinh kiem tra xem `choice` co bang `0` hay khong. Neu khac 0, vong lap tiep tuc in menu.
- `case 1: { ... break; }`: Ngoac nhon `{}` giup tao pham vi bien cuc bo (local scope) cho tung case, giup ban co the khai bao bien trung ten nhu `double a`, `double b` o cac case khac nhau ma khong bi loi trung ten bien.
- `break;`: Neu khong co `break`, chuong trinh se tiep tuc chay xuong case 2 du nguoi dung chi chon case 1.
- `default:`: Bat tat ca cac gia tri con lai (nhu -1, 9, 99) khong trung voi bat ky `case` nao.

---

### 5. Bay loi thuong gap
- **Bay 1: Quen tu khoa `break`.** Hien tuong fall-through se khien tat ca cac phep tinh ben duoi dong loat chay.
- **Bay 2: Bo qua buoc kiem tra mau so $b = 0$.** Luon chu dong kiem tra cac truong hop bien toan hoc de ung dung van hanh on dinh nhat.

---

## 6. Checklist hoan thanh Sprint 0 (Ready for Sprint 1)

Truoc khi bat dau hoc Sprint 1 ve chong crash console va thuat toan sap xep, hay dam bao ban da nam vung cac diem sau:

- [ ] Hieu su khac nhau giua `javac` (bien dich Bytecode) va `java` (chay JVM).
- [ ] Biet phan biet Primitive Types (`int`, `double`, `boolean`) va Reference Types (`String`).
- [ ] Khong bao gio so sanh hai `String` bang `==`, luon nho dung `.equals()`.
- [ ] Tu tin su dung cac cau truc re nhanh `if - else` va `switch - case`.
- [ ] Thanh thao cac loai vong lap `for`, `while`, `do - while`.
- [ ] Hieu cach khai bao, khoi tao va duyet mang 1 chieu ma khong bi loi `ArrayIndexOutOfBoundsException`.
