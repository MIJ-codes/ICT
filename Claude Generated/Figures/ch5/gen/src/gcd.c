#include <stdio.h>

int main()
{
    int a, b, r;

    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);

    // (a, b) becomes (b, a % b) until b is 0
    while (b != 0)
    {
        r = a % b;
        a = b;
        b = r;
    }
    printf("GCD = %d\n", a);
    return 0;
}
