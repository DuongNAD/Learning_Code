package com.bionexus;

import java.util.Scanner;

public class TinhThueThuNhap {
    private static final long GIAM_TRU_BAN_THAN = 9_000_000L; // thu nhập được miễn trừ cho bản thân
    private static final long GIAM_TRU_PHU_THUOC = 4_000_000L; // thu nhập được miễn trừ cho mỗi người phụ thuộc

    public static long fncPersonalIncomeTax(long sal, long te, int nod) {
        if (sal < 0) {
            return -1;
        }
        if (te < 0) {
            return -1;
        }
        if (nod < 0) {
            return -1;
        }

        long ti = sal - te - GIAM_TRU_BAN_THAN - GIAM_TRU_PHU_THUOC * nod; // thu nhập tính thuế

        if (ti <= 0) {
            return 0;
        }
        if (ti <= 5_000_000) {
            return Math.round(ti * 0.05);
        }
        if (ti <= 10_000_000) {
            return Math.round(ti * 0.10 - 250_000);
        }
        if (ti <= 20_000_000) {
            return Math.round(ti * 0.15 - 750_000);
        }
        if (ti <= 40_000_000) {
            return Math.round(ti * 0.20 - 2_250_000);
        }
        if (ti <= 80_000_000) {
            return Math.round(ti * 0.25 - 6_250_000);
        }
        return Math.round(ti * 0.30 - 16_250_000);
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.println("Nhập INCOME (sal):");
        long sal = scanner.nextLong();
        System.out.println("Nhập khoản miễn thuế (te) (không có thu nhập 0): ");
        long te = scanner.nextLong();
        System.out.println("Nhập số người phụ thuộc (nod):");
        int nod = scanner.nextInt();

        long tax = fncPersonalIncomeTax(sal, te, nod);
        System.out.println("\n =========== KẾT QUẢ ===========");
        if ((tax == -1)){
            System.out.println("Dữ liệu nhập vào không hợp lệ. Vui lòng kiểm tra lại.");
        }
        else {
            System.out.println("Thuế thu nhập cá nhân phải nộp: " + tax + " VND");
        }

        scanner.close();
    }
}
