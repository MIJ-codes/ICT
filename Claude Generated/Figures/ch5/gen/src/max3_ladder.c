#include <stdio.h>

int main()
{
    int a, b, c, max;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    if (a > b && a > c)  // a is bigger than both
    {
        max = a;
    }
    else if (b > c)  // a is not the largest; check b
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
