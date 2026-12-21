#include <stdio.h>

int main()
{
    int a;

    printf("Decimal number: ");
    // %d reads a decimal number
    scanf("%d", &a);
    // %o prints it in octal
    printf("Octal: %o\n", a);
    // %x prints it in hexadecimal
    printf("Hexadecimal: %x\n", a);
    return 0;
}
