#include <unistd.h>
#include <stdio.h>
#include <stdlib.h>


char *last_w(char *s, int i)
{
    char *a;
    char *b;

    int j = 0;

    while (i >= 0 && s[i] == ' ')
        i--;
    a = malloc((i + 2) * sizeof(char));
    b = malloc((i + 2) * sizeof(char));
    while(i >= 0 && s[i] != 32)
    {
        a[j] = s[i];
        i--;
        j++;
    }
    a[j] = '\0';

    i = 0;
    j--;
    while(j - i >= 0)
    {
        b[i] = a[j - i];
        i++;
    }
    b[i] = '\0';
    free(a);
    return b;

}

int main(int ac, char **av)
{
    if (ac == 2)
    {
        int i = 0;
        while(av[1][i])
            i++;
        char *a;
        a = last_w(av[1], i - 1);
        i = 0;
        while(a[i])
        {   
            write(1, &a[i], 1);
            i++;
        }
    }
    write(1, "\n", 1);

}