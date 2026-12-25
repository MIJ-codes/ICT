/*@
title: Inches to centimetres
input: 5
flow:
  in inch
  set cm = inch * 2.54
  out cm
@*/
#include <stdio.h>

int main()
{
    float inch, cm;

    printf("Enter inches: ");
    scanf("%f", &inch);
    // 1 inch = 2.54 centimetres
    cm = inch * 2.54;
    printf("Centimetre = %.2f\n", cm);
    return 0;
}
