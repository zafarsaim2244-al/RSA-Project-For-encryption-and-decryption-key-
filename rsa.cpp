#include "rsa.h"
#include <cctype>
using namespace std;

uint64 mul_mod(uint64 a, uint64 b, uint64 m) {
    if (!m) 
    throw invalid_argument("modulus must be positive");
    a %= m; 
    b %= m;
     uint64 result=0;
    while (b) {
        if (b & 1ULL) result=(result+a)%m;
        a=(a+a)%m; b/=2;
    }
    return result;
}

uint64 mod_exp(uint64 b, uint64 n, uint64 m) {
    if (!m) 
    throw invalid_argument("modulus must be positive");
    uint64 x=1%m, power=b%m;
    while(n) { 
        if(n&1ULL)
         x=mul_mod(x,power,m); 
        power=mul_mod(power,power,m); 
        n/=2; 
    }
    return x;
}

uint64 gcd(uint64 a,uint64 b){ 
    while(b){
        uint64 r=a%b;
        a=b;b=r;
    }
    return a; 
}

long long extended_gcd(long long a,long long b,long long &s,long long &t){
    if(b == 0){
        s = 1;
        t = 0;
        return a;
    }
    long long s1, t1;
    long long g = extended_gcd(b, a % b, s1, t1);
    s = t1;
    t = s1 - (a / b) * t1;
    return g;
}

uint64 mod_inverse(uint64 a,uint64 m){
    if(m==0 || m>=(1ULL<<63)) 
    throw invalid_argument("modulus out of supported range");
    long long s,t;
    long long g=extended_gcd((long long)a,(long long)m,s,t);
    if(g!=1) 
    throw invalid_argument("no inverse (e and phi are not coprime)");
    long long r=s%(long long)m;
    if(r<0)r+=(long long)m;
    return (uint64)r;
}

bool is_prime(uint64 n){
    if(n<2)
    return false;
    for(uint64 d=2;d<=n/d;d++)
    if(n%d==0)
    return false;
    return true;
}

void generate_keys(uint64 p, uint64 q, uint64 e, uint64 &n, uint64 &d){
    if(!is_prime(p) || !is_prime(q))
        throw invalid_argument("p and q must be prime");
    if(p == q)
        throw invalid_argument("p and q must be different");
    uint64 phi = (p - 1) * (q - 1);
    n = p * q;
    if(e <= 1 || e >= phi)
        throw invalid_argument("e must be greater than 1 and less than phi");
    if(gcd(e, phi) != 1)
        throw invalid_argument("e must be coprime to phi");
    d = mod_inverse(e, phi);
}

uint64 encrypt(uint64 M,uint64 n,uint64 e){
    if(M>=n)
    throw invalid_argument("message block must be less than n");
    return mod_exp(M,e,n);}
uint64 decrypt(uint64 C,uint64 n,uint64 d){
    if(C>=n)
    throw invalid_argument("ciphertext block must be less than n");return mod_exp(C,d,n);
}

int block_size(uint64 n){
    if(n<=25)
    throw invalid_argument("n must be greater than 25");
    uint64 z=25;int k=1;
    while(k<9){
        uint64 next=z*100+25;
        if(next>=n)break;
        z=next;++k;
    }
    return k;
}

string encrypt_text(const string &text,uint64 n,uint64 e){
    int k=block_size(n);
    string clean;
    for(unsigned char c:text)if(isalpha(c))clean.push_back((char)toupper(c));
    while(clean.size()%k)clean.push_back('X');
    string out;
    string ns=to_string(n);
    size_t width=ns.size();
    for(size_t i=0;i<clean.size();i+=k){
        uint64 M=0;for(int j=0;j<k;j++)M=M*100+(clean[i+j]-'A');
        uint64 C=encrypt(M,n,e);string cs=to_string(C);
        while(cs.size()<width)cs.insert(cs.begin(),'0');
        if(!out.empty())out+=' ';out+=cs;
    }
    return out;
}

string decrypt_text(const string &blocks,uint64 n,uint64 d){
    int k=block_size(n);string out;
    uint64 num=0;
    bool have=false;
    auto process=[&](){
        if(!have)
        return;
        uint64 M=decrypt(num,n,d);
        string letters(k,'A');
        for(int j=k-1;j>=0;j--){
            uint64 v=M%100;M/=100;
            if(v>25)
            throw invalid_argument("invalid letter block (key may be wrong)");
            letters[j]=(char)('A'+v);
        }
        out+=letters;num=0;
        have=false;
    };
    for(char c:blocks){
        if(c==' '||c=='\n'||c=='\t'){
            process();
        }
        else if(c>='0'&&c<='9'){
            num=num*10+(c-'0');
            have=true;
        }
            else 
            throw invalid_argument("ciphertext should contain digits and spaces");
        }
    
    
    // Remove trailing X padding added during encryption.
       process();
    return out;
}