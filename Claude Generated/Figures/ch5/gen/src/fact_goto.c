#include <stdio.h>

int main()
{
    int x, i;
    long fact;

again:
    printf("Enter a positive integer: ");
    scanf("%d", &x);
    if (x < 0)
    {
        printf("Negative number not allowed.\n");
        goto again;
    }

    fact = 1;
    for (i = 2; i <= x; i++)
    {
        fact = fact * i;
    }
    printf("Factorial = %ld\n", fact);
    return 0;
}
