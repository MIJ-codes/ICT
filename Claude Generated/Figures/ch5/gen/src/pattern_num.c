#include <stdio.h>

int main()
{
    int n, i, j;

    printf("How many lines: ");
    scanf("%d", &n);

    // outer loop: one round per line
    for (i = 1; i <= n; i++)
    {
        // inner loop: line i has i numbers
        for (j = 1; j <= i; j++)
        {
            printf("%d ", j);
        }
        // the line is finished
        printf("\n");
    }
    return 0;
}
