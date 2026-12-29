#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"
#include "swap.h"

TEST_CASE("swap"){
    int a = 10, b = 5;
    swap(&a, &b);
    CHECK(a == 5);
    CHECK(b == 10);

}

TEST_CASE("swap2") {
    int a = 10, b = 5;
    swap(&a, &b);
    CHECK(a == 5);
    CHECK(b == 10);
}