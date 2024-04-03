import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from scipy.stats import beta
from scipy.stats import gamma
from scipy.optimize import fsolve
from scipy.integrate import simps
from scipy.integrate import quad

########
# Foot #
########

# Given mean and median
mean = 1.13
median = 0.8

# Define a function to solve for parameters
def equations(params):
    k, theta = params
    eq1 = k * theta - mean  # Mean equation
    eq2 = theta * (2.506 * k ** 0.5) * np.exp(0.5772 * k) - median  # Median equation (approximation)
    return [eq1, eq2]

# Initial guess for parameters
guess = [1, 1]  # Initial guess for k and theta

# Solve the equations to find parameters
k, theta = fsolve(equations, guess)

# Generate random samples from the gamma distribution
data = gamma.rvs(k, scale=theta, size=10000)

# Normalize the data to match the mean and median
data *= mean / np.mean(data)
data *= median / np.median(data)

# Plot the histogram
plt.hist(data, bins=30, density=True, color='skyblue', alpha=0.7, label='Histogram')

# Plot the gamma distribution
x = np.linspace(0, max(data), 1000)
pdf = gamma.pdf(x, k, scale=theta)
plt.plot(x, pdf, color='blue', label='Gamma Distribution')

plt.title('Histogram with Normalized Gamma Distribution')
plt.xlabel('X')
plt.ylabel('Probability Density')
plt.grid(True)
plt.legend()
plt.show()

'''
# Define a function to solve for parameters
def equations(params):
    k, theta = params
    eq1 = k * theta - mean  # Mean equation
    eq2 = theta * (2.506 * k ** 0.5) * np.exp(0.5772 * k) - median  # Median equation (approximation)
    return [eq1, eq2]

# Initial guess for parameters
guess = [1, 1]  # Initial guess for k and theta

# Solve the equations to find parameters
k, theta = fsolve(equations, guess)

# Integrate the normalized gamma distribution between 0 and 2
x_range = np.linspace(2, 10, 1000)
pdf_values = gamma.pdf(x_range, k, scale=theta)
area_under_curve = simps(pdf_values, x_range)

print("Area under the curve between 2 and 10:", area_under_curve)
'''

########
# Bike #
########

# Mean and variance
mean = 2
variance = 0.4

# Standard deviation (since variance = std^2)
std_dev = np.sqrt(variance)

# Generate data points
x = np.linspace(mean - 3*std_dev, mean + 3*std_dev, 1000)
y = norm.pdf(x, mean, std_dev)

# Plot the Gaussian distribution
plt.plot(x, y, color='blue', label='Gaussian Distribution')

plt.title('Gaussian Distribution with Mean = 2 and Variance = 1')
plt.xlabel('X')
plt.ylabel('Probability Density')
plt.grid(True)
plt.legend()
plt.show()

'''
# Given mean and median
mean = 2
median = 4.1

# Define a function to solve for standard deviation (sigma)
def equations(sigma):
    eq1 = norm.ppf(0.5, loc=mean, scale=sigma) - median  # Median equation
    return eq1

# Initial guess for sigma
guess = 1.0

# Solve the equation to find sigma
sigma = fsolve(equations, guess)[0]

# Define the Gaussian distribution function
def gaussian_pdf(x):
    return norm.pdf(x, loc=mean, scale=sigma)

# Integrate the Gaussian distribution function between 0 and 2
area_under_curve, _ = quad(gaussian_pdf, 2, 10)

print("Area under the curve between 2 and 10:", area_under_curve)
'''

########
# Car #
########

# Given mean and median
mean = 4
median = 4.8

# Define a function to solve for standard deviation (sigma)
def equations(sigma):
    eq1 = norm.ppf(0.5, loc=mean, scale=sigma) - median  # Median equation
    return eq1

# Initial guess for sigma
guess = 1.0

# Solve the equation to find sigma
sigma = fsolve(equations, guess)[0]

# Generate data for the Gaussian distribution
x = np.linspace(mean - 3*sigma, mean + 3*sigma, 1000)
gaussian_dist = norm.pdf(x, loc=mean, scale=sigma)

# Generate random samples from the Gaussian distribution
data = np.random.normal(loc=mean, scale=sigma, size=10000)

# Plot the histogram
plt.hist(data, bins=30, density=True, color='skyblue', alpha=0.7)

# Plot the Gaussian distribution
plt.plot(x, gaussian_dist, color='blue')

plt.title('Car Distances Distribution')
plt.xlabel('Distance [km]')
plt.ylabel('Probability Density')
plt.legend()
plt.show()

# Given mean and median
mean = 4
median = 4.8

# Define a function to solve for standard deviation (sigma)
def equations(sigma):
    eq1 = norm.ppf(0.5, loc=mean, scale=sigma) - median  # Median equation
    return eq1

# Initial guess for sigma
guess = 1.0

# Solve the equation to find sigma
sigma = fsolve(equations, guess)[0]

# Define the Gaussian distribution function
def gaussian_pdf(x):
    return norm.pdf(x, loc=mean, scale=sigma)

# Integrate the Gaussian distribution function between 0 and 2
area_under_curve, _ = quad(gaussian_pdf, 10, 17)

print("Area under the curve between 10 and 17:", area_under_curve)


########
# Bus #
########

# Given mean and median
mean = 5
median = 0

# Define a function to solve for standard deviation (sigma)
def equations(sigma):
    eq1 = norm.ppf(0.5, loc=mean, scale=sigma) - median  # Median equation
    return eq1

# Initial guess for sigma
guess = 1.0

# Solve the equation to find sigma
sigma = fsolve(equations, guess)[0]

# Generate data for the Gaussian distribution
x = np.linspace(mean - 3*sigma, mean + 3*sigma, 1000)
gaussian_dist = norm.pdf(x, loc=mean, scale=sigma)

# Generate random samples from the Gaussian distribution
data = np.random.normal(loc=mean, scale=sigma, size=10000)

# Plot the histogram
plt.hist(data, bins=30, density=True, color='skyblue', alpha=0.7)

# Plot the Gaussian distribution
plt.plot(x, gaussian_dist, color='blue')

plt.title('Bus Distances Distribution')
plt.xlabel('Distance [km]')
plt.ylabel('Probability Density')
plt.legend()
plt.show()