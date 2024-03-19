import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, gamma, expon, lognorm, chi2
from scipy.optimize import curve_fit

# Sample data
data = np.array([1, 2, 3, 3, 3, 4, 4, 4, 5, 5, 6, 6, 6, 6, 7, 7, 7, 8, 8, 9])

# Define the distribution to fit
distribution = norm

# Fit the distribution parameters to the data
params = distribution.fit(data)

# Generate random numbers from the fitted distribution
fit_distribution = distribution(*params)
fit_data = fit_distribution.rvs(size=len(data))

# Plot the histogram of the data
plt.hist(data, bins=10, color='blue', alpha=0.5, label='Data')

# Plot the PDF of the fitted distribution
x = np.linspace(min(data), max(data), 1000)
plt.plot(x, fit_distribution.pdf(x) * len(data), color='red', label='Fitted distribution PDF')

# Add labels and legend
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.title('Histogram and Fitted Distribution')
plt.legend()

# Show plot
plt.show()