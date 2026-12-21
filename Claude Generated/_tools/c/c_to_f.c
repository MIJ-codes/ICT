/*@
title: Celsius to Fahrenheit
input: 37
flow:
  in c
  set f = 9 * c / 5 + 32
  out f
@*/
#include <stdio.h>

int main()
{
    float c, f;

    printf("Temperature in Celsius: ");
    scanf("%f", &c);
    // C/5 = (F - 32)/9, so F = 9C/5 + 32
    f = 9 * c / 5 + 32;
    printf("Temperature in Fahrenheit = %.2f\n", f);
    return 0;
}
