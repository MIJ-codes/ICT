/* Forced into every Chapter 5 program by _tools/c5.py (gcc -include). It makes the captured
   output look like a real console: whatever the program reads is printed back, the way the
   console shows what the student types. The programs themselves never see this file. */
#include <stdio.h>
#include <string.h>
static char c5_line[2048];
static char *c5_p = c5_line;
static int c5_used, c5_r;
static int c5_fill(void)
{
    if (!fgets(c5_line, sizeof c5_line, stdin)) { c5_line[0] = 0; c5_p = c5_line; return 0; }
    {   /* the typed line is marked @[ ... ]@ so the notes can show it in another colour */
        size_t k = strlen(c5_line);
        while (k && (c5_line[k - 1] == '\n' || c5_line[k - 1] == '\r')) { k--; }
        fputs("@[", stdout); fwrite(c5_line, 1, k, stdout); fputs("]@\n", stdout);
    }
    c5_p = c5_line;
    return 1;
}
/* scanf skips blanks and newlines before a number, so an empty rest of line means: read the next line. */
static void c5_need(const char *fmt)
{
    const char *q = c5_p;
    while (*q == ' ' || *q == '\t' || *q == '\n') { q++; }
    if (*q == 0 && !(fmt[0] == '%' && fmt[1] == 'c')) { c5_fill(); }
    else if (*c5_p == 0) { c5_fill(); }
}
#define scanf(fmt, ...) (c5_need(fmt), c5_used = 0, \
    c5_r = sscanf(c5_p, fmt "%n", __VA_ARGS__, &c5_used), c5_p += c5_used, c5_r)
static char *c5_gets(char *s)
{
    char *e;
    if (*c5_p == 0) { if (!c5_fill()) { return NULL; } }
    e = strchr(c5_p, '\n');
    if (e) { memcpy(s, c5_p, e - c5_p); s[e - c5_p] = 0; c5_p = e + 1; }
    else { strcpy(s, c5_p); c5_p += strlen(c5_p); }
    return s;
}
#define gets(s) c5_gets(s)
static int c5_getchar(void)
{
    if (*c5_p == 0) { if (!c5_fill()) { return EOF; } }
    return (unsigned char)*c5_p++;
}
#define getchar() c5_getchar()
