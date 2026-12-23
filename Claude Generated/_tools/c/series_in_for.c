/*@
title: A series from its first term, difference and last term (for)
variant: for loop
input: 2
input: 2
input: 10
flow:
  in a, d, n
  set i = a
  while i <= n
    out i
    next i = i + d
@*/
#include <stdio.h>

int main()
{
    int a, d, n, i;

    printf("First term: ");
    scanf("%d", &a);
    printf("Difference: ");
    scanf("%d", &d);
    printf("Last term: ");
    scanf("%d", &n);

    // only a, d and n change a series
    for (i = a; i <= n; i = i + d)
    {
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
