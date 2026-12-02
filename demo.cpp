#include "rsa.h"
#include <iostream>
#include <string>
#include <cctype>
using namespace std;

static string plaintext_blocks(const string &clean, uint64 n) {
    int k = block_size(n);
    string s = clean;
    while (s.size() % k) s.push_back('X');   

    string out;
    bool first = true;
    for (size_t i = 0; i < s.size(); i += k) {
        uint64 M = 0;
        for (int j = 0; j < k; j++)
            M = M * 100 + (s[i + j] - 'A');
        if (!first) out += ' ';
        out += to_string(M);
        first = false;
    }
    return out;
}

int main() {
    uint64 p, q, e, n, d;

    while (true) {
        cout << "Enter p q e: ";
        if (!(cin >> p >> q >> e)) {
            cout << "Invalid input. Try again.\n";
            cin.clear();
            cin.ignore(10000, '\n');
            continue;
        }
        try {
            generate_keys(p, q, e, n, d);
            break;                      
        } catch (const invalid_argument &ex) {
            cout << "Error: " << ex.what() << "\n";
        }
    }
    cin.ignore(10000, '\n');            

    int k = block_size(n);

    cout << "Public key: n = " << n << ", e = " << e << "\n";
    cout << "Private key: d = " << d << "\n";
    cout << "Block size: " << k << " letters\n";
    cout << "Message: ";
    string msg;
    getline(cin, msg);

    string cleaned;
    for (unsigned char c : msg)
        if (isalpha(c)) cleaned.push_back((char)toupper(c));
    string cipher = encrypt_text(msg, n, e);
    string blocks = plaintext_blocks(cleaned, n);

    cout << "Cleaned: " << cleaned << "\n";
    cout << "Plaintext blocks: " << blocks << "\n";
    cout << "Ciphertext: " << cipher << "\n";
    string recovered = decrypt_text(cipher, n, d);
    cout << "Decrypted: " << recovered << "\n";

    return 0;
}