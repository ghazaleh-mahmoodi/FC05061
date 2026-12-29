#include<stdio.h>

int factorial(int number) {
    // return number <= 1 
    // ? number 
    // : factorial(number - 1) * number;
    if(number <= 1 )
        return number;
    else
        return factorial(number - 1)*number;
}

int sum(int number) {
    
    if(number <= 0 )
        return number;
    else
        return sum(number - 1)+ number; 
}

// int fib(int number) {
//     // # 1 , 1 -> 2
//     // # 1 + 2 -> 3
// }

void main()
{
    int fact = factorial(5);
    printf("%d ", fact);
}
