#include <stdio.h>

int main()
{
    float f, m;

    printf("Enter feet: ");
    scanf("%f", &f);
    m = f / 3.28;  // 1 metre = 3.28 feet
    printf("Metre = %.2f\n", m);
    return 0;
}
