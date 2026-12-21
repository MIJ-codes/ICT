#include <stdio.h>

int main()
{
    int a, b, max;

    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);

    // if a > b is true, max = a; otherwise max = b
    max = (a > b) ? a : b;
    printf("Larger = %d\n", max);
    return 0;
}
