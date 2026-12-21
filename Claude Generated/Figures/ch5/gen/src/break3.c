#include <stdio.h>

int main()
{
    int a;

    for (a = 1; a <= 6; a++)
    {
        printf("%d\n", a);
        if (a == 3)
        {
            // leave the loop now; 4, 5, 6 are never printed
            break;
        }
    }
    return 0;
}
