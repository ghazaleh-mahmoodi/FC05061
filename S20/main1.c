#include<stdio.h>

void main234()
{
    char nums[5] = {1,2,3,4,5};
    int w = 7;
    int* n = &w;
    printf("%x\n", w);
}

void main3()
{
    char nums[5] = {1,2,3,4,5};
    int w = 7;
    int* n = &w;
    printf("%x\n", w);
    printf("%x\n", *n);
    n = (int*) nums;
    printf("%x\n", *n);
    printf("%x\n", n[0]);
    printf("%x\n", n[1]);
    printf("%x\n", n[2]);
    printf("%x\n", n[3]);
}

int sum(int* nums, int len)
{    
    int i = 0;
    int sum = 0;
    while (i < len)
    {
        sum = sum + nums[i];
        i++;   
    }
    return sum;
}

int sum1(int* nums, int len)
{   
    int sum=0; 
    for (int i=0; i<len; i++)
    {
        sum = sum + *(nums+i);
    }
    return sum;
}

// pointer arithmatic

int sum2(int* nums, int len)
{
    int i = 0, sum = 0;
    while (i < len)
    {
        sum += *nums;
        nums++; 
        i++;
    }
    return sum;
}

void main3333()
{
    int nums[] = {-1,-2,3,4,7};
    int s = sum2(nums, 5);
    printf("%d\n", s);
}

void main333()
{
    char nums[5] = {1,2,3,4,5};
    int i = 0;
    while (i < 50)
    {
        printf("%c ", 64 + nums[i]);
        i++;
    }
}