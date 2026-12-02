# RSA-Project-For-encryption-and-decryption-key-
 This  Project is related   to  the things in getting the encrypted text message as this is being used to get the decrypted message 
RSA Cryptography Implementation (Discrete Mathematics Project)

A comprehensive implementation of the RSA (Rivest–Shamir–Adleman) public-key cryptosystem developed as part of a Discrete Mathematics coursework project. This repository contains the core cryptographic engine written in C++, along with a Command-Line Interface (CLI), a Graphical User Interface (GUI) built in Python, unit tests, and a demonstration of key-breaking (factorization) vulnerabilities on small primes.

📁 Repository Structure

rsa/
├── rsa.h           # Header file declaring RSA key generation, encryption, and decryption functions
├── rsa.cpp         # Core C++ implementation of modular arithmetic, Euclidean algorithm, and RSA logic
├── rsa_cli.cpp     # Command-line interface for interactive encryption and decryption
├── rsa_ui.py       # Python-based Graphical User Interface (GUI) wrapper for the RSA engine
├── demo.cpp        # Standalone demonstration script showcasing a full RSA workflow
├── break_key.cpp   # Demonstration of brute-force/factorization attacks on weak RSA keys
├── test_rsa.cpp    # Unit testing suite to verify encryption/decryption accuracy and edge cases
└── a.txt           # Sample plaintext/input file for testing file-based operations


✨ Features

Core C++ Cryptographic Engine (rsa.h, rsa.cpp):

Prime number generation and primality testing.

Calculation of Euler's Totient Function: $\phi(n) = (p - 1)(q - 1)$.

Greatest Common Divisor (GCD) and Extended Euclidean Algorithm for computing the modular multiplicative inverse ($d \equiv e^{-1} \pmod{\phi(n)}$).

Fast Modular Exponentiation for efficient encryption ($c \equiv m^e \pmod n$) and decryption ($m \equiv c^d \pmod n$).

Interactive Interfaces:

CLI (rsa_cli.cpp): Terminal-based menu for quick key generation, message encryption, and decryption.

GUI (rsa_ui.py): User-friendly Python interface for visualizing keys, ciphertext, and plaintext.

Cryptanalysis & Testing:

Key Breaking (break_key.cpp): Illustrates why large prime numbers are essential in RSA by factoring small moduli $n$ to recover the private key $d$.

Automated Tests (test_rsa.cpp): Validates mathematical correctness across multiple test vectors.

🛠️ Prerequisites

To compile and run the components of this project, ensure you have the following installed:

C++ Compiler: g++ (supporting C++11 or later) or clang++

Python: Python 3.x (for running rsa_ui.py)

🚀 Getting Started

1. Clone the Repository

git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name/rsa


2. Compile the C++ Executables

You can compile the individual modules using g++:

Compile the CLI:

g++ -std=c++11 rsa.cpp rsa_cli.cpp -o rsa_cli


Compile the Demo:

g++ -std=c++11 rsa.cpp demo.cpp -o demo


Compile the Key-Breaking Simulation:

g++ -std=c++11 rsa.cpp break_key.cpp -o break_key


Compile the Test Suite:

g++ -std=c++11 rsa.cpp test_rsa.cpp -o test_rsa


3. Run the Applications

Run the Command-Line Interface:

./rsa_cli


Run the Python GUI:

python3 rsa_ui.py


(Note: Ensure the compiled C++ binaries are in the same directory if rsa_ui.py invokes them via subprocess, or follow any specific prompts inside the UI).

Run the Tests:

./test_rsa


🧮 Mathematical Background

The RSA algorithm relies on the practical difficulty of factoring the product of two large prime numbers:

Key Generation:

Choose two distinct prime numbers $p$ and $q$.

Compute $n = p \times q$.

Compute $\phi(n) = (p - 1)(q - 1)$.

Choose an integer $e$ such that $1 < e < \phi(n)$ and $\gcd(e, \phi(n)) = 1$.

Determine $d$ as $d \equiv e^{-1} \pmod{\phi(n)}$.

Encryption:

$$c \equiv m^e \pmod n$$

Decryption:

Saim Zafar  
BSCS FAST LAHORE
25F-0646
