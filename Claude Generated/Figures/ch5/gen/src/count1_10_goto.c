#include <stdio.h>

int main()
{
    int i;

    i = 1;
again:  // a label: a name and a colon
    printf("%d ", i);
    i = i + 1;
    if (i <= 10)
    {
        // jump back to the label
        goto again;
    }
    printf("\n");
    return 0;
}
