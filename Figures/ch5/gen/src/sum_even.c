#include <stdio.h>

int main()
{
    int a, sum = 0;

    for (a = 1; a <= 100; a++)
    {
        if (a % 2 != 0)  // odd: skip it
        {
            continue;
        }
        sum = sum + a;
    }
    printf("Even sum = %d\n", sum);
    return 0;
}
