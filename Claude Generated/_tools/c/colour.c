/*@
title: Colour from its first letter (switch)
run: r
run: b
run: g
flow:
  in ch
  if ch is 'r'
    out "Red"
  elif ch is 'w'
    out "White"
  elif ch is 'b'
    out "Black"
  else
    out "Wrong choice"
@*/
#include <stdio.h>

int main()
{
    char ch;

    printf("First letter of Red, White or Black: ");
    scanf("%c", &ch);

    switch (ch)
    {
        case 'r':  // ch is 'r'
            printf("You chose Red.\n");
            break;  // leave the switch
        case 'w':
            printf("You chose White.\n");
            break;
        case 'b':
            printf("You chose Black.\n");
            break;
        default:  // no case matched
            printf("Wrong choice!\n");
    }
    return 0;
}
