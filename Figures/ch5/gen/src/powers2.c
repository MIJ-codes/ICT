#include <stdio.h>

int main()
{
    int t;

    // the update doubles t: 1 2 4 8 16
    for (t = 1; t <= 16; t = t * 2)
    {
        printf("%d ", t);
    }
    printf("\n");
    return 0;
}
