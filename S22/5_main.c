#include<stdio.h>

// for | while | do..while


void main()
{
    int i = 10;
    
    do
    {
        printf("in do while : %d\n", i);
        i++;
    } while (i < 5);

    while (i < 5)
    {
        printf("in while : %d", i);
        i++;
    }
    

    int a;
    do
    {
        scanf("%d", &a);
    } while (a < 0 || a >20); 


    // while (condition)
    // {
    //     TODO
    // }
    

}