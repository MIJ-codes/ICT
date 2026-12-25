/*@
title: Prime or not (for + break)
run: 13
run: 15
flow:
  in n
  set p = 1, i = 2
  while i <= n - 1
    if n % i == 0
      set p = 0
      break
    next i = i + 1
  if p == 1
    out "prime"
  else
    out "not prime"
@*/
#include <stdio.h>

int main()
{
    int n, i, p;

    printf("Enter a number: ");
    scanf("%d", &n);

    // p = 1: no divisor found yet
    p = 1;
    for (i = 2; i <= n - 1; i++)
    {
        if (n % i == 0)
        {
            // a divisor: not prime; stop
            p = 0;
            break;
        }
    }
    if (p == 1)
    {
        printf("%d is prime\n", n);
    }
    else
    {
        printf("%d is not prime\n", n);
    }
    return 0;
}
