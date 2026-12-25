/*@
share: sum_n_for
variant: while loop
input: 5
@*/
#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter n: ");
    scanf("%d", &n);

    sum = 0;
    i = 1;
    while (i <= n)
    {
        sum = sum + i;
        i++;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
