/*@
title: Count the characters of a string with a loop
input: Programming
flow:
  in str
  set count = 0, i = 0
  while str[i] != end mark
    set count = count + 1
    next i = i + 1
  out count
@*/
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
