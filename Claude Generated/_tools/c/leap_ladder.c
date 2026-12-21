/*@
title: Leap year (else-if ladder)
run: 2000
run: 2024
run: 1900
flow:
  in y
  if y % 400 == 0
    out "Leap year"
  elif y % 100 != 0 && // y % 4 == 0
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

    if (y % 400 == 0)
    {
        printf("%d is a leap year.\n", y);
    }
    else if (y % 100 != 0 && y % 4 == 0)
    {
        printf("%d is a leap year.\n", y);
    }
    else
    {
        printf("%d is not a leap year.\n", y);
    }
    return 0;
}
