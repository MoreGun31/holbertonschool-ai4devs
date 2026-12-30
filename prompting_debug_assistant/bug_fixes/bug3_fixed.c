#include <stdio.h>

int is_even(int num) {
    if (num % 2 == 0) {
        return 1;
    }
    return 0;
}

int main(void) {
    int value = 4;
    if (is_even(value)) {
        printf("%d is even\n", value);
    } else {
        printf("%d is odd\n", value);
    }
    value = 7;
    if (is_even(value)) {
        printf("%d is even\n", value);
    } else {
        printf("%d is odd\n", value);
    }
    return 0;
}
