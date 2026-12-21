#include <stdio.h>

int main()
{
    int i, t, sum;

    sum = 0;
    t = 3;
    for (i = 1; i <= 30; i++)
    {
        sum = sum + t;
        // the next term is 4 more
        t = t + 4;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
