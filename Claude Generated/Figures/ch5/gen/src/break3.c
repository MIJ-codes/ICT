#include <stdio.h>

int main()
{
    int a;

    for (a = 1; a <= 6; a++)
    {
        printf("%d\n", a);
        if (a == 3)
        {
            // leave: 4, 5, 6 never print
            break;
        }
    }
    return 0;
}
