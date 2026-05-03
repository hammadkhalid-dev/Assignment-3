p = 17   
a = 2
b = 2
G = (5, 1)  
def mod_inverse(n, p):
    return pow(n, -1, p)
def point_add(P, Q):
    if P == Q:
        return point_double(P)
    x1, y1 = P
    x2, y2 = Q
    m = ((y2 - y1) * mod_inverse(x2 - x1, p)) % p
    x3 = (m*m - x1 - x2) % p
    y3 = (m*(x1 - x3) - y1) % p
    return (x3, y3)
def point_double(P):
    x, y = P
    m = ((3*x*x + a) * mod_inverse(2*y, p)) % p
    x3 = (m*m - 2*x) % p
    y3 = (m*(x - x3) - y) % p
    return (x3, y3)
def scalar_mult(k, P):
    result = P
    for i in range(k - 1):
        result = point_add(result, P)
    return result
private_key = 3
public_key = scalar_mult(private_key, G)
print("Private Key:", private_key)
print("Public Key:", public_key)
message = 7   
k = 2         
C1 = scalar_mult(k, G)
C2 = message + scalar_mult(k, public_key)[0]   # simplified
print("\nEncrypted:")
print("C1:", C1)
print("C2:", C2)
shared_secret = scalar_mult(private_key, C1)
decrypted_message = C2 - shared_secret[0]
print("\nDecrypted Message:", decrypted_message)