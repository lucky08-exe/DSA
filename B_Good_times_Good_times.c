#include <stdio.h>

int good(x) {
    int digits[10] = {0};
    int count = 0;
    while(x>0){
        int d = x%10;
        if (!digits[d]) {
            digits[d] = 1;
            count++; }
        if(count>2) 
            return 0;
        x/=10;

    }
    return 1;
}


int main() {

int t = 0;
scanf("%d", &t);

while(t--) {
    int x = 0;
    scanf("%d", &x);

    while( )


}

}