/*@
share: fact_for
variant: while loop
input: 5
@*/
#include <stdio.h>

int main()
{
    int n, i;
    long fact;

    printf("Enter n: ");
    scanf("%d", &n);

    fact = 1;
    i = 1;
    while (i <= n)
    {
        fact = fact * i;
        i = i + 1;
    }
    printf("Factorial = %ld\n", fact);
    return 0;
}
