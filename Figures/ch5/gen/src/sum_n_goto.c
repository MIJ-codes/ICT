#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter n: ");
    scanf("%d", &n);

    sum = 0;
    i = 1;
    // the label marks the top of the body
again:
    sum = sum + i;
    i = i + 1;
    // the test: jump back while it is true
    if (i <= n)
    {
        goto again;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
