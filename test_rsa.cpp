#include "rsa.h"
#include <iostream>
using namespace std;

int failed = 0;

void check(bool cond, const string &label) {
    if (!cond) { cout << "FAIL: " << label << "\n"; failed++; }
}

template <class F>
void check_throws(F fn, const string &label) {
    bool threw = false;
    try { fn(); } catch (const invalid_argument &) { threw = true; }
    if (!threw) { cout << "FAIL (no throw): " << label << "\n"; failed++; }
}

int main() {
    // B0 mul_mod
    check(mul_mod(7,8,5) == 1, "mul_mod(7,8,5)");
    check(mul_mod(0,99,7) == 0, "mul_mod(0,99,7)");
    check(mul_mod(123456789012ULL, 987654321098ULL, 1000036000099ULL) == 813538246183ULL,
          "mul_mod big");

    // B1 mod_exp
    check(mod_exp(3,644,645) == 36, "mod_exp(3,644,645)");
    check(mod_exp(1819,13,2537) == 2081, "mod_exp(1819,13,2537)");
    check(mod_exp(5,0,7) == 1, "mod_exp(5,0,7)");
    // Note: spec value 140625001 is incorrect; Python pow(2,100000000,1000000007) = 494499948.
    check(mod_exp(2,100000000ULL,1000000007ULL) == 494499948ULL, "mod_exp big");

    // B2 gcd
    check(gcd(252,198) == 18, "gcd(252,198)");
    check(gcd(13,2436) == 1, "gcd(13,2436)");
    check(gcd(17,0) == 17, "gcd(17,0)");

    // B3 extended_gcd
    long long s, t;
    check(extended_gcd(252,198,s,t) == 18 && s == 4 && t == -5, "ext_gcd 252,198");
    check(extended_gcd(4620,101,s,t) == 1 && s == -35 && t == 1601, "ext_gcd 4620,101");

    // B4 mod_inverse
    check(mod_inverse(3,7) == 5, "inv 3,7");
    check(mod_inverse(101,4620) == 1601, "inv 101,4620");
    check(mod_inverse(13,2436) == 937, "inv 13,2436");
    check_throws([]{ mod_inverse(2,6); }, "inv 2,6 throws");

    // B5 is_prime
    check(is_prime(2) && is_prime(2539) && is_prime(1000003), "is_prime positives");
    check(!is_prime(0) && !is_prime(1) && !is_prime(2537) && !is_prime(561),
          "is_prime negatives");

    // B6 generate_keys
    uint64 n, e = 13, d;
    generate_keys(43, 59, e, n, d);
    check(n == 2537, "gen n=2537");
    check(d == 937, "gen d=937");
    check_throws([]{ uint64 a,b; generate_keys(42,59,13,a,b); }, "gen non-prime");
    check_throws([]{ uint64 a,b; generate_keys(43,43,13,a,b); }, "gen p==q");
    check_throws([]{ uint64 a,b; generate_keys(43,59,2,a,b); },  "gen bad e");

    // B7 encrypt / decrypt
    check(encrypt(1819,2537,13) == 2081, "enc 1819");
    check(encrypt(1415,2537,13) == 2182, "enc 1415");
    check(decrypt(981,2537,937) == 704, "dec 981");
    check(decrypt(461,2537,937) == 1115, "dec 461");
    check_throws([]{ encrypt(2537,2537,13); }, "enc M>=n throws");
    check_throws([]{ decrypt(2537,2537,937); }, "dec C>=n throws");

    // B8 block_size + text
    check(block_size(2537) == 2, "block_size 2537");
    check(encrypt_text("STOP", 2537, 13) == "2081 2182", "enc_text STOP");
    check(encrypt_text("Stop!", 2537, 13) == "2081 2182", "enc_text Stop!");
    check(encrypt_text("abc", 2537, 13) == "0001 0027", "enc_text abc");
    check(decrypt_text("0981 0461", 2537, 937) == "HELP", "dec_text HELP");
    check(decrypt_text(encrypt_text("DISCRETE", 2537, 13), 2537, 937) == "DISCRETE",
          "round-trip DISCRETE");
    check(decrypt_text(encrypt_text("abc", 2537, 13), 2537, 937) == "ABCX",
          "keep padding X");

    if (failed == 0) cout << "All tests passed.\n";
    else             cout << failed << " test(s) failed.\n";
    return failed == 0 ? 0 : 1;
}