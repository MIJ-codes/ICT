#include <stdio.h>

int main()
{
    int y, days;

    printf("Enter a year: ");
    scanf("%d", &y);

    if ((y % 400 == 0) || (y % 100 != 0 && y % 4 == 0))
    {
        days = 29;  // leap year
    }
    else
    {
        days = 28;
    }
    printf("February %d has %d days.\n", y, days);
    return 0;
}
