#include<stdio.h>

unsigned int is_perfect(unsigned int n)
{
    int sum = 0;

    for(int i=1; i<n; i++)
    {
        if(n%i ==0)
        {
            sum+=i;
        }
    }

    // return n==sum;
    if(sum == n)
        return 1;
    else
        return 0;
}

void main()
{
    for(int i = 1; i<=1000; i++)
        if(is_perfect(i))
            printf("is perfect %d \n", i);

}
