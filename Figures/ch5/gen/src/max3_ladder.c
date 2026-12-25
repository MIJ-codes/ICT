#include <stdio.h>

int main()
{
    int a, b, c, max;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    // a is bigger than both
    if (a > b && a > c)
    {
        max = a;
    }
    // a is not the largest; check b
    else if (b > c)
    {
        max = b;
    }
    else  // neither a nor b
    {
        max = c;
    }
    printf("Largest = %d\n", max);
    return 0;
}
