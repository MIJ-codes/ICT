#include <stdio.h>

int main()
{
    char ch;

    printf("Enter a letter: ");
    ch = getchar();

    switch (ch)
    {
        // a case with no break runs into the next
        case 'a':
        case 'A':
        case 'e':
        case 'E':
        case 'i':
        case 'I':
        case 'o':
        case 'O':
        case 'u':
        case 'U':
            printf("%c is a vowel.\n", ch);
            break;
        default:
            printf("%c is a consonant.\n", ch);
    }
    return 0;
}
