#include <stdio.h>

int main()
{
    int n;

    printf("Enter a number: ");
    scanf("%d", &n);

    // every if is checked; only a true one prints
    if (n > 0)
    {
        printf("%d is positive.\n", n);
    }
    if (n < 0)
    {
        printf("%d is negative.\n", n);
    }
    if (n == 0)
    {
        printf("The number is zero.\n");
    }
    return 0;
}
