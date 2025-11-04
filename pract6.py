#6th
from scipy.stats import norm

mu = 70
sigma = 10

# (a) P(X < 80)
p_less_80 = norm.cdf(80, loc=mu, scale=sigma)

# (b) P(60 ≤ X ≤ 85)
p_60_85 = norm.cdf(85, loc=mu, scale=sigma) - norm.cdf(60, loc=mu, scale=sigma)

# (c) PDF at X = 75
pdf_75 = norm.pdf(75, loc=mu, scale=sigma)

print("Normal Distribution:")
print("P(X < 80):", round(p_less_80, 4))
print("P(60 ≤ X ≤ 85):", round(p_60_85, 4))
print("f(75):", round(pdf_75, 4))

#
from scipy.stats import expon

rate = 0.2
scale = 1 / rate  # scale = 5

# (a) P(X < 5)
p_less_5 = expon.cdf(5, scale=scale)

# (b) P(X > 10)
p_greater_10 = 1 - expon.cdf(10, scale=scale)

# (c) PDF at X = 3
pdf_3 = expon.pdf(3, scale=scale)

print("\nExponential Distribution:")
print("P(X < 5):", round(p_less_5, 4))
print("P(X > 10):", round(p_greater_10, 4))
print("f(3):", round(pdf_3, 4))