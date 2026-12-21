#include <stdio.h>
#include <math.h>  // sqrt() is in math.h

int main()
{
    float a, b, c, s, area;

    printf("Enter the three sides: ");
    scanf("%f %f %f", &a, &b, &c);
    // half of the perimeter
    s = (a + b + c) / 2;
    // Heron's formula
    area = sqrt(s * (s - a) * (s - b) * (s - c));
    printf("Area of the triangle = %.2f\n", area);
    return 0;
}
