#include<stdio.h>

void print_array(char** names, int len)
{

    // for (int i = 0; i < len; i++)
    // {
    //     printf("%s\n",names[i]);
    // }
    
    for (int i = 0; i < len; i++)
    {
        // printf("%s\n",names[i]);
        int j = 0;
        while (names[i][j] != '\0')
        {
            printf("%c",names[i][j]);
            j++;
        }
        printf("\n");
        
    }
}

void print_int_array(int** nums, int* nums_count, int count)
{
    for (int i = 0; i < count; i++)
    {
        printf("%p\n", nums[i]);
        printf("%p\n", *(nums+i));
        for (int j = 0; j < nums_count[i]; j++)
        {
            // printf("%d ", nums[i][j]);
            printf("%d ", *(*(nums+i)+j));
            
        }
        printf("\n");   
    } 
}

void  sum_array(int** nums, int* nums_count, int count, int * result)
{
    for (int i = 0; i < count; i++)
    {
        for (int j = 0; j < nums_count[i]; j++)
        {
            *result = *result + nums[i][j];      
        }
    } 
}

void  sum_array2(int** nums, int* nums_count, int count, int * result_arr)
{
    for (int i = 0; i < count; i++)
    {
        for (int j = 0; j < nums_count[i]; j++)
        {
               //TODO
        }
    } 
}

void main()
{
    int n1[] = {1, 2, 3, 4};
    int n2[] = {2, 4, 5};
    int n3[] = {1};

    // for (int i = 0; i < 4; i++)
    // {
    //     printf("%d\n", n1[i]);
    // }
    
    int* nums[] = {n1, n2, n3};
    int nums_count[3] = {4, 3, 1};
    int count = 3;
    int result = 0;
    int result_arr[3]={0};

    print_int_array(nums, nums_count, count);
    sum_array(nums, nums_count, count, &result);
    printf("%d \n", result);
    // sum_array2(nums, nums_count, count, result_arr);
}

void main2()
{
    int a[]={1, 2, 3};

    char s1[]="Ali";
    char s2[]={'M','a','r','y','a','m','\0'};
    char s3[]="Zahra";

    char* names[3]={s1, s2, s3};
    // char* names[3]={"Ali", "Maryam", "Zahra"};
    
    print_array(names, 3);
}