/*@
title: A cow tied to a pillar: path and area
input: 7
flow:
  in x
  set len = 2 * 3.1416 * x
  set area = 3.1416 * x * x
  out len, area
@*/
#include <stdio.h>

int main()
{
    float x, len, area;

    printf("Length of the rope (metre): ");
    scanf("%f", &x);
    // one round = circumference = 2 pi r
    len = 2 * 3.1416 * x;
    // the grass it can reach = pi r squared
    area = 3.1416 * x * x;
    printf("Length of the path = %.2f metre\n", len);
    printf("Area = %.2f square metre\n", area);
    return 0;
}
