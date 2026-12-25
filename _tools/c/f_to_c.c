/*@
title: Fahrenheit to Celsius
input: 98.6
flow:
  in f
  set c = (f - 32) * 5 / 9
  out c
@*/
#include <stdio.h>

int main()
{
    float f, c;

    printf("Fahrenheit: ");
    scanf("%f", &f);
    // C = 5(F - 32)/9
    c = (f - 32) * 5 / 9;
    printf("Celsius = %.2f\n", c);
    return 0;
}
