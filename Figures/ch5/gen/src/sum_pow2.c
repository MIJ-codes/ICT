#include <stdio.h>

int main()
{
    int n, t, sum;

    printf("Enter the last term: ");
    scanf("%d", &n);

    sum = 0;
    for (t = 1; t <= n; t = t * 2)
    {
        sum = sum + t;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
