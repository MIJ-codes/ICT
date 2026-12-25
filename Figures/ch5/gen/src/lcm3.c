#include <stdio.h>

int main()
{
    int a, b, c, x, lcm;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    // start at the largest number
    x = (a > b) ? (a > c ? a : c)
                : (b > c ? b : c);
    // go up; the first common
    // multiple is the least one
    for ( ; x <= a * b * c; x++)
    {
        if (x % a == 0 && x % b == 0
            && x % c == 0)
        {
            lcm = x;
            break;
        }
    }
    printf("LCM = %d\n", lcm);
    return 0;
}
