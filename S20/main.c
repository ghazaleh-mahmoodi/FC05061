#include<stdio.h>


void sum_prod(int a, int b, int* s, int* p)
{
    *s = a + b;
    *p = a * b;   
}


void main()
{
    int sum=0xffaabbaa, prod=0xffffbbbb;
    sum_prod(5, 10, &sum, &prod );
    printf("sum: %d, prod: %d\n", sum, prod);
}
