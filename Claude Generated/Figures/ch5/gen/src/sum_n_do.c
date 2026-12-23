#include <stdio.h>

int main()
{
    int n, i, sum;

    printf("Enter n: ");
    scanf("%d", &n);

    sum = 0;
    // the start value: before the loop
    i = 1;
    do
    {
        sum = sum + i;
        // the step: at the end of the body
        i = i + 1;
    // the test: after the body, with a ;
    } while (i <= n);
    printf("Sum = %d\n", sum);
    return 0;
}
