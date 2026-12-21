/*@
title: Leap year (if-else)
run: 2024
run: 1900
run: 2000
flow:
  in y
  if y % 400 == 0 || // (y % 100 != 0 && y % 4 == 0)
    out "Leap year"
  else
    out "Not a leap year"
@*/
#include <stdio.h>

int main()
{
    int y;

    printf("Enter a year: ");
    scanf("%d", &y);

    // leap: by 400, or by 4 but not by 100
    if ((y % 400 == 0) || (y % 100 != 0 && y % 4 == 0))
    {
        printf("%d is a leap year.\n", y);
    }
    else
    {
        printf("%d is not a leap year.\n", y);
    }
    return 0;
}
