#include <stdio.h>

int main()
{
    char cl, sl;

    printf("Enter a capital letter: ");
    scanf("%c", &cl);
    sl = cl + 32;  // small = capital + 32
    printf("Small letter: %c\n", sl);
    return 0;
}
