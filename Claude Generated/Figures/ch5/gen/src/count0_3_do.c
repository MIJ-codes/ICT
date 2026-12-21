#include <stdio.h>

int main()
{
    int i;

    i = 0;
    do  // the body runs first ...
    {
        printf("%d\n", i);
        i = i + 1;
    // ... then the test (note the ;)
    } while (i < 4);
    return 0;
}
