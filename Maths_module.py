import math

print("------ Number functions ------")

# ceil(x): Round number UP
# Example: 4.3 → 5
print("ceil(4.3) =", math.ceil(4.3))

# floor(x): Round number DOWN
# Example: 4.7 → 4
print("floor(4.7) =", math.floor(4.7))

# trunc(x): Cut off the decimal part
# Example: -2.7 → -2
print("trunc(-2.7) =", math.trunc(-2.7))

# factorial(n): Multiply numbers from 1 to n
# Example: 5! = 5×4×3×2×1 = 120
print("factorial(5) =", math.factorial(5))

# isqrt(n): Whole number square root
# Example: √17 ≈ 4.1 → gives 4
print("isqrt(17) =", math.isqrt(17))

# comb(n, k): Ways to choose items
# Example: Choose 2 from 5 → 10 ways
print("comb(5, 2) =", math.comb(5, 2))

# perm(n, k): Ways to arrange items
# Example: Arrange 2 from 5 → 20 ways
print("perm(5, 2) =", math.perm(5, 2))

# lcm(a, b): Smallest number both can divide
# Example: LCM of 12 and 18 = 36
print("lcm(12, 18) =", math.lcm(12, 18))

# gcd(a, b): Biggest number that divides both
# Example: GCD of 36 and 60 = 12
print("gcd(36, 60) =", math.gcd(36, 60))

# fsum(list): Add numbers correctly
# Example: 0.1 × 10 = 1.0
print("fsum([0.1]*10) =", math.fsum([0.1]*10))

# fmod(x, y): Remainder after division
# Example: 7.5 ÷ 2.3 → remainder
print("fmod(7.5, 2.3) =", math.fmod(7.5, 2.3))


print("\n------ Power and Logs ------")

# pow(x, y): x to the power y
# Example: 2³ = 8
print("pow(2, 3) =", math.pow(2, 3))

# sqrt(x): Square root
# Example: √16 = 4
print("sqrt(16) =", math.sqrt(16))

# log(x): Natural log
# Example: ln(10)
print("log(10) =", math.log(10))

# log(x, base): Log in any base
# Example: log₁₀(100) = 2
print("log(100, 10) =", math.log(100, 10))

# log2(x): Log base 2
# Example: log₂(8) = 3
print("log2(8) =", math.log2(8))

# log10(x): Log base 10
# Example: log₁₀(1000) = 3
print("log10(1000) =", math.log10(1000))


print("\n------ Trigonometry ------")

# sin(angle): Sine value
# Example: sin(90°) = 1
print("sin(pi/2) =", math.sin(math.pi/2))

# cos(angle): Cosine value
# Example: cos(180°) = -1
print("cos(pi) =", math.cos(math.pi))

# tan(angle): Tangent value
# Example: tan(45°) = 1
print("tan(pi/4) =", math.tan(math.pi/4))


print("\n------ Angles conversion ------")

# degrees(x): Change radians to degrees
# Example: π rad = 180°
print("degrees(pi) =", math.degrees(math.pi))

# radians(x): Change degrees to radians
# Example: 180° = π rad
print("radians(180) =", math.radians(180))


print("\n------ Special functions ------")

# gamma(x): Like factorial (Gamma(n) = (n-1)!)
# Example: Gamma(5) = 4! = 24
print("gamma(5) =", math.gamma(5))


print("\n------ Check numbers ------")

# isfinite(x): True if number is normal
print("isfinite(1000) =", math.isfinite(1000))

# isinf(x): True if number is infinity
print("isinf(float('inf')) =", math.isinf(float('inf')))

# isnan(x): True if number is Not-a-Number
print("isnan(float('nan')) =", math.isnan(float('nan')))


print("\n------ Constants ------")

print("pi =", math.pi)    # 3.14159...
print("e =", math.e)      # 2.718...
print("tau =", math.tau)  # 6.283... (2π)
print("inf =", math.inf)  # Infinity
print("nan =", math.nan)  # Not a number