/*@
share: fact_do
variant: if-goto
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
again:
    fact = fact * i;
    i = i + 1;
    if (i <= n)
    {
        goto again;
    }
    printf("Factorial = %ld\n", fact);
    return 0;
}
