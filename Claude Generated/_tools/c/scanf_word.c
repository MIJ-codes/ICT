/*@
title: scanf("%s") reads only one word
input: Adnan Jaame
flow:
  in name
  out name
@*/
#include <stdio.h>

int main()
{
    char name[20];

    printf("Enter your name: ");
    // no & for a string; %s stops at the first space
    scanf("%s", name);
    printf("Your name is %s.\n", name);
    return 0;
}
