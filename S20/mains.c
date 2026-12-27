#include<stdio.h>


void main()
{
    char pchName[15] = "01234567891234";
    printf("Hey %s !!!\n", pchName);
    pchName[0] = 'A';
    pchName[1] = 'l';
    pchName[2] = 'i';
    pchName[3] = 0;
    char pch[20] = "I don't love you!";
    printf("Hey %s !!!, %s\n", pchName, pch);

    pchName[3] = ' ';
    pchName[8] = 0;

    printf("%s", pchName);

}