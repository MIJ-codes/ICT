/*@
title: Vowel or consonant (switch)
run: U
run: R
flow:
  in ch
  if ch is a, e, i, o, u // (small or capital)
    out "Vowel"
  else
    out "Consonant"
@*/
#include <stdio.h>

int main()
{
    char ch;

    printf("Enter a letter: ");
    ch = getchar();

    switch (ch)
    {
        // no break: runs on to next case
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
            printf("%c: vowel\n", ch);
            break;
        default:
            printf("%c: consonant\n", ch);
    }
    return 0;
}
