#include <stdio.h>

int main()
{
    int n, i, t;

    printf("How many terms: ");
    scanf("%d", &n);

    t = 1;
    for (i = 1; i <= n; i++)
    {
        printf("%d ", t);
        // the gap grows: +1, +2, +3, ...
        t = t + i;
    }
    printf("\n");
    return 0;
}
