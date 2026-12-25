#include <stdio.h>

int main()
{
    int a, b, c, max;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    if (a > b)
    {
        // a beat b; now compare a with c
        if (a > c)
        {
            max = a;
        }
        else
        {
            max = c;
        }
    }
    else
    {
        // b beat a; now compare b with c
        if (b > c)
        {
            max = b;
        }
        else
        {
            max = c;
        }
    }
    printf("Largest = %d\n", max);
    return 0;
}
