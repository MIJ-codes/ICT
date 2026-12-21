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
