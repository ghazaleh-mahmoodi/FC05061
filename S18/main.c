#include<stdio.h>

unsigned int get_bit(unsigned int n, unsigned int i)
{
    return (n>>i)%2;
}

unsigned int get_bit1(unsigned int n, unsigned int i)
{
    return (n&(1<<i)) > 0;
}

unsigned int set_bit(unsigned int n, unsigned int i)
{
    return n | (1<<i);
}

unsigned int set_bit1(unsigned int n, unsigned int i)
{
    if (get_bit(n, i)==0)
    {
        n = n + (1<<i);
    }
    
    return n;
}

unsigned int reset_bit(unsigned int n, unsigned int i)
{
    if(get_bit(n, i))
    {
        n = n^(1<<i);
    }
    return n;
}

unsigned int reset_bit2(unsigned int n, unsigned int i)
{
    n = ~n;
    n = set_bit(n, i);
    return ~n;
}

unsigned int reset_bit3(unsigned int n, unsigned int i)
{

    return n&(~(1<<i));
}

unsigned int flip_bit(unsigned int n, unsigned int i)
{
    return n^(1<<i);
}

unsigned int flip_bit2(unsigned int n, unsigned int i)
{
    if(get_bit(n, i))
        return reset_bit(n, i);
    
    else
        return set_bit(n, i);
}

unsigned int swap_bit(unsigned int n, unsigned int i, unsigned int j)
{
    
    if(get_bit(n, i) != get_bit(n, j))
    {
        n = n^(1<<j);
        n = n^(1<<i);
    }

    return n;

}

unsigned int swap_bit2(unsigned int n, unsigned int i, unsigned int j)
{
    
    int bit_i = get_bit(n, i);              
    int bit_j = get_bit(n, j);

    if(bit_i!=bit_j)
    {
        if(bit_i)
            n = reset_bit(n, j);
        else
            n = set_bit(n, j);
        ////////////////////////
        if(bit_j)
            n = reset_bit(n, i);
        else
            n = set_bit(n, i);
    }

    return n;

}


unsigned int reset_bit5(unsigned int n, unsigned int i)
{
    return (n>>i)&0;
}

void main()
{
    unsigned int x = 0b1010;//4byte
    // unsigned int x = 10;
    printf("%d\n", x);

    for(int i=sizeof(x)*8 -1; i>=0;i--)
        printf("%d", get_bit1(x, i));


    x = flip_bit2(x, 1);

    printf("\n---\n");

    for(int i=sizeof(x)*8 -1; i>=0;i--)
        printf("%d", get_bit1(x, i));


}


