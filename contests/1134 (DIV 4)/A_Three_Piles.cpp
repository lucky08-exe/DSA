#include <stdio.h>

int main() {
    int t;
    scanf("%d", &t);
    while(t--) {
        int a,b,c;
        scanf("%d", &a);
        scanf("%d", &b);
        scanf("%d", &c);
    
        if (c-1 == b && a+1 == b){
            if (a == c)
                printf("NO\n");
            else
                printf("YES\n");
        }
        else
            printf("NO\n");


    }

}