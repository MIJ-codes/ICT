#include <stdio.h>
#include <string.h>

int main()
{
    char str[100];

    printf("Enter a string: ");
    gets(str);
    // reverses the string in place
    strrev(str);
    printf("Reverse: ");
    puts(str);
    return 0;
}
