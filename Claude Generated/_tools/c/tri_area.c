/*@
title: Area of a triangle from base and height
input: 10 6
flow:
  in b, h
  set area = 0.5 * b * h
  out area
@*/
#include <stdio.h>

int main()
{
    float b, h, area;

    printf("Enter base and height: ");
    scanf("%f %f", &b, &h);  // %f reads a float
    // area = (1/2) x base x height
    area = 0.5 * b * h;
    // %.2f: 2 digits after the point
    printf("Area of the triangle = %.2f\n", area);
    return 0;
}
