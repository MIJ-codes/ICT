#include <stdio.h>

int main()
{
    int a;

    printf("Hexadecimal number: ");
    // %x reads a hexadecimal number
    scanf("%x", &a);
    printf("Decimal number: %d\n", a);
    printf("Octal number: %o\n", a);
    return 0;
}
