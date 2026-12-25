#include <stdio.h>

int main()
{
    int n, i;
    long fact;

    printf("Enter n: ");
    scanf("%d", &n);

    fact = 1;
    i = 1;
    do
    {
        fact = fact * i;
        i = i + 1;
    } while (i <= n);
    printf("Factorial = %ld\n", fact);
    return 0;
}
