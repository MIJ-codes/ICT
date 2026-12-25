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

    // only a, d and n change a series
    for (i = a; i <= n; i = i + d)
    {
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
