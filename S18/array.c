#include<stdio.h>

void main()
{
    // a=[1, 2, 3, 10.5, 'A'] python
 
    int a[3] = {1, 2, 3.98};
    
    printf("%d\n", sizeof(a));
    printf("%d\n", sizeof(a[0]));

    printf("len a %d\n",  sizeof(a)/sizeof(a[0]));

    printf("%d\n", a[2]);

}