/*@
share: odd_for
variant: while loop
input: 9
@*/
#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter the last term: ");
    scanf("%d", &n);

    sum = 0;
    i = 1;
    while (i <= n)
    {
        sum = sum + i;
        i = i + 2;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
