/*@
title: Area of a circle
input: 5
flow:
  in r
  set area = 3.1416 * r * r
  out area
@*/
#include <stdio.h>

int main()
{
    float r, area;

    printf("Enter the radius: ");
    scanf("%f", &r);
    // area = pi r squared
    area = 3.1416 * r * r;
    printf("Area = %.2f\n", area);
    return 0;
}
