/*@
title: Length of a string (strlen)
input: Adnan Jaame
flow:
  in str
  set len = strlen(str)
  out len
@*/
#include <stdio.h>
// strlen() is in string.h
#include <string.h>

int main()
{
    char str[100];
    int len;

    printf("Enter a string: ");
    gets(str);
    // counts characters, spaces too;
    // the end mark '\0' is not counted
    len = strlen(str);
    printf("Length = %d\n", len);
    return 0;
}
