# 0 ".\\2_main.c"
# 0 "<built-in>"
# 0 "<command-line>"
# 1 ".\\2_main.c"

# 1 ".\\swap.h" 1
void swap(int *a, int *b)
{
    int temp = *a;
    *a = *b;
    *b = temp;
}
# 3 ".\\2_main.c" 2



void main()
{
    int a = 10;
    int b = 5;

    swap(&a, &b);


}
