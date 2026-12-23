/*@
share: series_in_for
variant: while loop
input: 2
input: 2
input: 10
@*/
#include <stdio.h>

int main()
{
    int a, d, n, i;

    printf("First term: ");
    scanf("%d", &a);
    printf("Difference: ");
    scanf("%d", &d);
    printf("Last term: ");
    scanf("%d", &n);

    i = a;
    while (i <= n)
    {
        printf("%d ", i);
        i = i + d;
    }
    printf("\n");
    return 0;
}
