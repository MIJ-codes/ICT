#include <stdio.h>

int main()
{
    int a;

    // no condition: an infinite loop
    for ( ; ; )
    {
        printf("Enter a positive number: ");
        scanf("%d", &a);
        if (a < 0)
        {
            // negative: ask again
            continue;
        }
        else
        {
            // positive: leave the loop
            break;
        }
    }
    printf("You entered %d\n", a);
    return 0;
}
