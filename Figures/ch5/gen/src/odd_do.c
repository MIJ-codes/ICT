#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter the last term: ");
    scanf("%d", &n);

    sum = 0;
    i = 1;
    do
    {
        sum = sum + i;
        i = i + 2;
    } while (i <= n);
    printf("Sum = %d\n", sum);
    return 0;
}
