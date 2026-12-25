#include <stdio.h>

int main()
{
    int i, t, sum;

    sum = 0;
    t = 3;
    for (i = 1; i <= 7; i++)
    {
        sum = sum + t;
        // next term: 3 times this one
        t = t * 3;
    }
    printf("Sum = %d\n", sum);
    return 0;
}
