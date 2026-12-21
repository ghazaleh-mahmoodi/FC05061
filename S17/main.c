#include<stdio.h>

void main()
{
    //for i in range(start, stop, step)
    //start/condition/step
    for(int i=0; i<=10;i++)
    {
        printf("%d\n", i);
    }

    for(int i=0; i<=10;i+=2)
    {
        printf("%d\n", i);
    }
}