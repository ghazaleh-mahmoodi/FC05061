#include <stdio.h>
#include "swap.h"
#define number 10
// #define print_number(a, b) printf("a : %d, b: %d", a, b);
#define CHECK(cnd)        \
    if (cnd == true)      \
        printf("pass\n"); \
    else                  \
        printf("fail");

void main()
{
    int a = number;
    int b = 5;

    swap(&a, &b);
    CHECK(a == 5);
    CHECK(b == 10);

    // if(b==10)
    //     printf("pass\n");
    // else
    //     printf("fail");

    // printf("a : %d, b: %d", a, b);
    // print_number(a, b);
}
