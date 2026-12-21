#include <stdio.h>

int main()
{
    float f, c;

    printf("Temperature in Fahrenheit: ");
    scanf("%f", &f);
    c = (f - 32) * 5 / 9;  // C = 5(F - 32)/9
    printf("Temperature in Celsius = %.2f\n", c);
    return 0;
}
