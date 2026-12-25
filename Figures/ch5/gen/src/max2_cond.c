#include <stdio.h>

int main()
{
    int a, b, max;

    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);

    // a > b true: max = a; else max = b
    max = (a > b) ? a : b;
    printf("Larger = %d\n", max);
    return 0;
}
