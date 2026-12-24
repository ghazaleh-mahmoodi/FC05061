#include<stdio.h>


void print_starts(unsigned int n)
{
    char starts = '*';
    for(int i = 1; i<=n; i++) // number of line
    {
        for(int j = 1; j<=i; j++) // number of starts
        {
            printf("%c", starts);
        }
        
        printf("\n");
    }
}


void main()
{
    // print_starts(5);
    
    //*
    //** 
    //***
    // int n = 4;
    // for(int i = 1; i<=n; i++) // tedad khat ha
    // {
    //     for(int j = 1; j<=i; j++) // number of starts
    //     {
    //         printf("*");
    //     }
        
    //     printf("\n");
    // }

    // **** -> 0 space / 4 stars 
    //  *** -> 1 space / 3 star
    //   ** -> 2 space / 2 starts
    //    * -> 3 space / 1 starts

    // ****
    // ****
    // ****
    // ****

    // int n = 4;
    // for(int i = 1; i<=n; i++) // number of line
    // {
    //     for(int j = 1; j<=n; j++) // number of starts
    //     {
    //         if(i<j)
    //             printf("*");
    //         else
    //             printf(" ");
    //     }
        
    //     printf("\n");
    // }

    // int n = 4;
    // for(int i = n; i>=0; i--) // number of line
    // {
    //     for(int j = 0; j<i; j++) // number of starts
    //         printf(" ");
        
    //     for(int j=i; j>=1; j--)
    //         printf("*");
        
        
    //     printf("\n");
    // }

    // A .. Z
    // for(char i = 'A'; i<='Z'; i++)
    //     printf("%d : %c\n", i, i);
    
    // for(int i = 65; i<=90; i++)
    //     printf("%d : %c\n", i, i);

    // for(int i = 0; i<=26; i++)
    //     printf("%d : %c\n", 'A'+i,  'A'+i);

    //in range(0 , 10)
    //start / condition
    
    int j;
    for(j=1; j==1; j++) 
    {
        printf("*");
        j--;
    }

}