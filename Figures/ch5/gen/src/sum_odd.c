#include <stdio.h>

int main()
{
    int a, sum = 0;

    for (a = 1; a <= 100; a++)
    {
        if (a % 2 == 0)  // even: skip it
        {
            continue;
        }
        sum = sum + a;
    }
    printf("Odd sum = %d\n", sum);
    return 0;
}
