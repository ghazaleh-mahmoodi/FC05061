#include <stdio.h>

void swap(int* pa, int* pb)
{
    int t = *pa;
    *pa = *pb;
    *pb = t;
}

void getinput(int* pa)
{
    *pa = 5;
}

void main()
{
    int a;
    getinput(&a);
    printf("a:%d\n", a);
}

void main89234()
{
    int a, b;
    scanf("%d %d", &a, &b);
    printf("a:%d b:%d\n", a, b);
    swap(&a, &b);
    printf("a:%d b:%d\n", a, b);
}

void main55()
{
    int a, b;
    scanf("%d %d", &a, &b);
    printf("a:%d b:%d\n", a, b);
    printf("a(%p) and b(%p) have been swapped\n", &a, &b);
    int * pa = &a;
    int * pb = &b;
    printf("pa: %p, pb: %p\n", pa, pb);
    printf("a: %d, b: %d\n", *pa , *pb);
    // swap(a, b);
    printf("a:%d b:%d\n", a, b);
}


void main3()
{
    int a, b;
    scanf("%d %d", &a, &b);
    printf("a:%d b:%d\n", a, b);
    printf("a and b have been swapped\n");
    int t = a;
    a = b;
    b = t;
    printf("a:%d b:%d\n", a, b);
}


void main1()
{
    int n;
    scanf("%d", &n);
    printf("%d", n * 2);
}