/*@
title: Average of three numbers
input: 10 20 45
flow:
  in a, b, c
  set avg = (a + b + c) / 3
  out avg
@*/
#include <stdio.h>

int main()
{
    float a, b, c, avg;

    printf("Enter three numbers: ");
    scanf("%f %f %f", &a, &b, &c);

    avg = (a + b + c) / 3;
    printf("Average = %.2f\n", avg);
    return 0;
}
