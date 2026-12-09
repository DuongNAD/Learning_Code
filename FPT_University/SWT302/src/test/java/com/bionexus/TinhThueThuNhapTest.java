package com.bionexus;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

/**
 * Question 2 - minimum unit test cases for 100% statement and 100% decision coverage.
 *
 * Flowchart has 9 decisions: sal<0, te<0, nod<0, ti>0, ti>5M, ti>10M, ti>20M, ti>40M, ti>80M.
 * Every "Yes" of sal/te/nod and every "No" of the ti decisions ends the function with a return,
 * so each of them needs its own test: 3 (return -1) + 7 (return 0, 5%, 10%, 15%, 20%, 25%, 30%) = 10.
 * Fewer than 10 is impossible: one test can reach only one return box.
 *
 * ti = sal - te - 9,000,000 - nod * 4,000,000
 * Every expected value below is computed by hand from the flowchart, not by running the code.
 */
public class TinhThueThuNhapTest {

    /**
     * UTC01: sal < 0 -> return -1
     * sal = -1; te = 0; nod = 0
     * Phủ nhánh: sal < 0 = Yes
     */
    @Test
    @DisplayName("UTC01 - sal âm: trả về -1")
    void testSalAm() {
        long sal = -1L;
        long te = 0L;
        int nod = 0;

        long expected = -1L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC02: te < 0 -> return -1
     * sal = 10,000,000; te = -1; nod = 0
     * Phủ nhánh: sal < 0 = No, te < 0 = Yes
     */
    @Test
    @DisplayName("UTC02 - te âm: trả về -1")
    void testTeAm() {
        long sal = 10_000_000L;
        long te = -1L;
        int nod = 0;

        long expected = -1L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC03: nod < 0 -> return -1
     * sal = 10,000,000; te = 0; nod = -1
     * Phủ nhánh: sal < 0 = No, te < 0 = No, nod < 0 = Yes
     */
    @Test
    @DisplayName("UTC03 - nod âm: trả về -1")
    void testNodAm() {
        long sal = 10_000_000L;
        long te = 0L;
        int nod = -1;

        long expected = -1L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC04: ti <= 0 -> return 0
     * sal = 5,000,000; te = 0; nod = 0
     * ti  = 5,000,000 - 0 - 9,000,000 - 0 = -4,000,000
     * tax = 0
     * Phủ nhánh: nod < 0 = No, ti > 0 = No
     */
    @Test
    @DisplayName("UTC04 - ti không dương: thuế 0")
    void testTiKhongDuong() {
        long sal = 5_000_000L;
        long te = 0L;
        int nod = 0;

        long expected = 0L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC05: 0 < ti <= 5,000,000 -> 5% * ti
     * sal = 10,000,000; te = 0; nod = 0
     * ti  = 10,000,000 - 0 - 9,000,000 - 0 = 1,000,000
     * tax = 5% * 1,000,000 = 50,000
     * Phủ nhánh: ti > 0 = Yes, ti > 5,000,000 = No
     */
    @Test
    @DisplayName("UTC05 - ti đến 5 triệu: thuế 5%")
    void testTiDen5Trieu() {
        long sal = 10_000_000L;
        long te = 0L;
        int nod = 0;

        long expected = 50_000L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC06: 5,000,000 < ti <= 10,000,000 -> 10% * ti - 250,000
     * sal = 16,000,000; te = 0; nod = 0
     * ti  = 16,000,000 - 0 - 9,000,000 - 0 = 7,000,000
     * tax = 10% * 7,000,000 - 250,000 = 450,000
     * Phủ nhánh: ti > 5,000,000 = Yes, ti > 10,000,000 = No
     */
    @Test
    @DisplayName("UTC06 - ti trên 5 đến 10 triệu: 10% * ti - 250,000")
    void testTiDen10Trieu() {
        long sal = 16_000_000L;
        long te = 0L;
        int nod = 0;

        long expected = 450_000L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC07: 10,000,000 < ti <= 20,000,000 -> 15% * ti - 750,000
     * sal = 20,000,000; te = 0; nod = 0
     * ti  = 20,000,000 - 0 - 9,000,000 - 0 = 11,000,000
     * tax = 15% * 11,000,000 - 750,000 = 1,650,000 - 750,000 = 900,000
     * Phủ nhánh: ti > 10,000,000 = Yes, ti > 20,000,000 = No
     */
    @Test
    @DisplayName("UTC07 - ti trên 10 đến 20 triệu: 15% * ti - 750,000")
    void testTiDen20Trieu() {
        long sal = 20_000_000L;
        long te = 0L;
        int nod = 0;

        long expected = 900_000L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC08: 20,000,000 < ti <= 40,000,000 -> 20% * ti - 2,250,000
     * sal = 30,000,000; te = 0; nod = 0
     * ti  = 30,000,000 - 0 - 9,000,000 - 0 = 21,000,000
     * tax = 20% * 21,000,000 - 2,250,000 = 4,200,000 - 2,250,000 = 1,950,000
     * Phủ nhánh: ti > 20,000,000 = Yes, ti > 40,000,000 = No
     */
    @Test
    @DisplayName("UTC08 - ti trên 20 đến 40 triệu: 20% * ti - 2,250,000")
    void testTiDen40Trieu() {
        long sal = 30_000_000L;
        long te = 0L;
        int nod = 0;

        long expected = 1_950_000L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC09: 40,000,000 < ti <= 80,000,000 -> 25% * ti - 6,250,000
     * sal = 74,000,000; te = 5,000,000; nod = 0
     * ti  = 74,000,000 - 5,000,000 - 9,000,000 - 0 = 60,000,000
     * tax = 25% * 60,000,000 - 6,250,000 = 15,000,000 - 6,250,000 = 8,750,000
     * Phủ nhánh: ti > 40,000,000 = Yes, ti > 80,000,000 = No
     */
    @Test
    @DisplayName("UTC09 - ti trên 40 đến 80 triệu: 25% * ti - 6,250,000")
    void testTiDen80Trieu() {
        long sal = 74_000_000L;
        long te = 5_000_000L;
        int nod = 0;

        long expected = 8_750_000L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }

    /**
     * UTC10: ti > 80,000,000 -> 30% * ti - 16,250,000
     * sal = 117,000,000; te = 0; nod = 2
     * ti  = 117,000,000 - 0 - 9,000,000 - 2 * 4,000,000 = 100,000,000
     * tax = 30% * 100,000,000 - 16,250,000 = 30,000,000 - 16,250,000 = 13,750,000
     * Phủ nhánh: ti > 80,000,000 = Yes
     */
    @Test
    @DisplayName("UTC10 - ti trên 80 triệu: 30% * ti - 16,250,000")
    void testTiTren80Trieu() {
        long sal = 117_000_000L;
        long te = 0L;
        int nod = 2;

        long expected = 13_750_000L;
        long actual = TinhThueThuNhap.fncPersonalIncomeTax(sal, te, nod);

        assertEquals(expected, actual);
    }
}
