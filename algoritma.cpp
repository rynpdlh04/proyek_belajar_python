#include<iostream> 
#include<iomanip>
using namespace std;

int main() {
string kalimat = "Jl. Candi Mulyo 1 No. 25"; 
int lowerCase = 0;
int upperCase = 0; 
int angka = 0;
int lainnya = 0;

for (char kar : kalimat) {
if (kar >= 'a' && kar <= 'z') 
{ lowerCase++;
} 
else if (kar >= 'A' && kar <= 'Z')
{ upperCase++;
} 
else if (kar >= '0' && kar <= '9') { angka++;
} 
else {
lainnya++;
}
}

int totalHuruf = lowerCase + upperCase;

cout << "Jumlah Huruf Kecil = " << lowerCase << endl; cout << "Jumlah Huruf Besar = " << upperCase << endl; cout << "Jumlah Angka = " << angka << endl;
cout << "Jumlah Selainnya = " << lainnya << endl; cout << "Total Huruf = " << totalHuruf << endl; return 0;
}
