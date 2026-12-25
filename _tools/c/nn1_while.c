/*@
share: nn1_for
variant: while loop
input: 100
@*/
#include <stdio.h>

int main()
{
    int n, i;
    long sum;

    printf("Enter n: ");
    scanf("%d", &n);

    sum = 0;
    i = 1;
    while (i <= n)
    {
        sum = sum + i * (i + 1);
        i = i + 1;
    }
    printf("Sum = %ld\n", sum);
    return 0;
}
