/*@
share: odd_do
variant: if-goto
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
again:
    sum = sum + i;
    i = i + 2;
    if (i <= n)
    {
        goto again;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
