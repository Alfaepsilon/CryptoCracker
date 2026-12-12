from CryptoCracker.Helpers import cc_gcd, cc_powmod


def CMA():
    

# #include <gmp.h>
# #include <stdint.h>
# #include <stdio.h>
# #include <stdlib.h>
# #include "Helpers/Helpers.h"
# // mpz_t N, mpz_t e1, mpz_t e2, mpz_t c1, mpz_t c2
# void CMA(int argc, char* argv) {
#     mpz_t res1, res2, e1, e2, c1, c2, N, c1_x, c2_y;
#     mpz_t* bezout = malloc(3 * sizeof(mpz_t));
#     mpz_inits(res1, res2, e1, e2, c1, c2, N, bezout, c1_x, c2_y, (mpz_ptr)NULL);

#     cc_gcd(res1, e1, e2);
#     cc_gcd(res2, c2, N);
#     if (mpz_cmp_ui(res1, 1) != 0 || mpz_cmp_ui(res2, 1) != 0) {
#         printf("e1 and e2 or c2 and N are not relative prime.");
#         exit;
#     }
#     extended_euclidean(bezout, e1, e2, false);
#     if(mpz_sgn(bezout[1]) < 0 || mpz_sgn(bezout[2]) < 0){
#         mpz_t inverse;
#         mpz_init(inverse);
#         extended_euclidean(inverse, c1, N, false);
#     }
#     cc_powmod(c1_x, c1, bezout[1], N);
#     cc_powmod(c2_y, c2, bezout[2], N);
# }