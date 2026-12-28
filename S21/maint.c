#include<stdio.h>

int calc_len1(char* pch)
{
    // calc len
    int len = 0;
    while (pch[len] != '\0')
    {
        len++;
    }
    
    return len;
}


int calc_len(char* pch)
{
    // calc len
    int len = 0;
    while (*pch != 0)
    {
        pch++;
        len++;
    }
    
    return len;
}

void str_copy(char* pchSrc, char* pchTgt)
{
    while (*pchSrc != '\0')
    {
        *pchTgt = *pchSrc;
        pchSrc++;
        pchTgt++;
    }
    
    *pchTgt=0; // *pchTgt='\0';
}

void str_reverse(char* pch)
{
    int len = calc_len(pch)-1;
    int i = 0;
    char temp;

    while (i < len/2)
    {
        temp = pch[i]; // 
        pch[i]=pch[len-i];
        pch[len-i] = temp;
        i++;
    }
    
}

void str_append(char* pchMain, char* pchNew)
{
    int i = calc_len(pchMain);
    while (*pchNew != '\0')
    {
        pchMain[i] = *pchNew;
        pchNew++;
        i++;
    } 
}



int sum(int a, int b)
{
    return a+b;
}

void sum1(int a, int b, int*sum)
{
    *sum = a+b;
}

void main()
{
    int a = 10;
    int b = 20;
    int num = sum(a, b);

    int result;
    sum1(a, b, &result);

    char pchName[15] = "012  34";
    int len = calc_len(pchName);

    printf("len string : %d\n", len);
    printf("len array : %d\n", sizeof(pchName)/sizeof(pchName[0]));

    char pchName_c[10];
    str_copy(pchName, pchName_c);
    printf("copy : %s\n", pchName_c);
    
    char pchName_c1[10] = " Ali";
    str_append(pchName, pchName_c1);
    printf("append : %s\n", pchName);
    printf("%s %s", pchName,pchName_c1);

    //warning
    char n[3] = "ALI 0123456";
    printf("%s\n", n);

}