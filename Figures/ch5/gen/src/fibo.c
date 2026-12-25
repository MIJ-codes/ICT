#include <stdio.h>

int main()
{
    int n, i, f1, f2, f3;

    printf("How many numbers: ");
    scanf("%d", &n);

    // the first two numbers
    f1 = 0;
    f2 = 1;
    for (i = 1; i <= n; i++)
    {
        printf("%d ", f1);
        // the next number = sum of the two before it
        f3 = f1 + f2;
        // move one place on
        f1 = f2;
        f2 = f3;
    }
    printf("\n");
    return 0;
}
