#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter n: ");
    scanf("%d", &n);

    sum = 0;
    for (i = 1; i <= n; i++)
    {
        // add the square of the term
        sum = sum + i * i;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
