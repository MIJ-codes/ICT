#include <stdio.h>
#include <string.h>

int main()
{
    char str[100];

    printf("Enter a string: ");
    gets(str);
    // every letter to capital
    strupr(str);
    printf("Upper case: ");
    puts(str);
    // every letter to small letter
    strlwr(str);
    printf("Lower case: ");
    puts(str);
    return 0;
}
