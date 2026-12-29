#include<stdio.h>

int min(int a, int b)
{   
    // cnd 
    //? true 
    //: false

    return a<b ? a : b;
    // if(a<b)
    //     return a;
    // else
    //     return b;
}

void main()
{
    int a = 10;
    int b = 5;
    int min_num = min(a, b);
    printf("min :%d  ", min_num);
}