#include "rsa.h"
#include <iostream>
#include <string>
#include <cctype>
using namespace std;

int main(int argc,char**argv){
    if(argc<4){
        cerr<<"Usage: rsa_cli p q e [message]\n";
        return 1;}
    
    try{
       uint64 p=stoull(argv[1]),q=stoull(argv[2]),e=stoull(argv[3]),n,d;
        generate_keys(p,q,e,n,d);
        string msg;
        if(argc>=5)msg=argv[4];else getline(cin,msg);
        
        string cleaned;
        for(unsigned char c:msg)if(isalpha(c))cleaned.push_back((char)toupper(c));
        
        string cipher=encrypt_text(msg,n,e), recovered=decrypt_text(cipher,n,d);
        
        cout<<"n="<<n<<"\ne="<<e<<"\nd="<<d<<"\nk="<<block_size(n)<<"\ncleaned="<<cleaned<<"\nciphertext="<<cipher<<"\nrecovered="<<recovered<<"\n";
    }catch(const exception&ex){
        cerr<<"Error: "<<ex.what()<<"\n";
        return 2;
    }
}