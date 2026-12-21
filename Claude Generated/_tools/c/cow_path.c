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

    printf("Rope length (metre): ");
    scanf("%f", &x);
    // one round = circumference = 2 pi r
    len = 2 * 3.1416 * x;
    // grass it can reach = pi r squared
    area = 3.1416 * x * x;
    printf("Path = %.2f m\n", len);
    printf("Area = %.2f sq m\n", area);
    return 0;
}
