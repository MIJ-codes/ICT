#include <stdio.h>

int main()
{
    char str[100];
    int i, count;

    printf("Enter a string: ");
    gets(str);

    count = 0;
    // a string ends with the mark '\0'
    for (i = 0; str[i] != '\0'; i++)
    {
        count = count + 1;
    }
    printf("Characters = %d\n", count);
    return 0;
}
