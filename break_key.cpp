#include "rsa.h"
#include <iostream>
#include <string>
using namespace std;
int main(){
 const uint64 n=1000036000099ULL,e=65537;
 const std::string ciphertext="0614157364221 0502078796304 0031583460315";
 uint64 p=0;for(uint64 d=2;d<=n/d;d++)
 if(n%d==0){
    p=d;
    break;
}
 if(!p){
    std::cerr<<"Factor not found\\n";
    return 1;
}
uint64 q=n/p,phi=(p-1)*(q-1);
 try{
    uint64 private_d=mod_inverse(e,phi);
    cout<<"p = "<<p<<"\nq = "<<q<<"\nd = "<<private_d<<"\nMessage = "<<decrypt_text(ciphertext,n,private_d)<<"\n";}
 catch(const std::exception&ex){
    std::cerr<<ex.what()<<"\n";return 2;
}
}
