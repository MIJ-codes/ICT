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
