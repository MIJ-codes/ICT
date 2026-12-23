#include <stdio.h>

int main()
{
    int n, i;
    long sum;

    printf("Enter n: ");
    scanf("%d", &n);

    sum = 0;
    for (i = 1; i <= n; i++)
    {
        // the term i is i x (i + 1)
        sum = sum + i * (i + 1);
    }
    printf("Sum = %ld\n", sum);
    return 0;
}
