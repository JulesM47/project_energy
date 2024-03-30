import numpy as np
import matplotlib.pyplot as plt

########
# foot #
########

# Parameters for the gamma distribution to achieve mean and median
mean_distance = 1.13
median_distance = 0.8

# Calculate shape and scale parameters of the gamma distribution
shape = (mean_distance / median_distance) ** 2
scale = median_distance / shape

# Generate sample data of walking distances (in kilometers) using gamma distribution
walking_distances = np.random.gamma(shape, scale, size=1000)

# Plotting the normalized histogram
plt.hist(walking_distances, bins=10, color='skyblue', edgecolor='black', alpha=0.7, density=True)
plt.title('Normalized Distribution of Walking Distances')
plt.xlabel('Distance (km)')
plt.ylabel('Probability')
plt.show()

########
# bike #
########

mean_distance = 2
median_distance = 4.1

# Calculate shape and scale parameters of the gamma distribution
shape = (mean_distance / median_distance) ** 2
scale = median_distance / shape

# Generate sample data of walking distances (in kilometers) using gamma distribution
cycling_distances = np.random.gamma(shape, scale, size=1000)

# Plotting the normalized histogram
plt.hist(cycling_distances, bins=50, color='skyblue', edgecolor='black', alpha=0.7, density=True)
plt.title('Normalized Distribution of Cycling Distances')
plt.xlabel('Distance (km)')
plt.ylabel('Probability')
plt.show()

########
# car #
########

mean_distance = 3
median_distance = 4.8

# Calculate shape and scale parameters of the gamma distribution
shape = (mean_distance / median_distance) ** 2
scale = median_distance / shape

# Generate sample data of walking distances (in kilometers) using gamma distribution
car_distances = np.random.gamma(shape, scale, size=1000)

# Plotting the normalized histogram
plt.hist(car_distances, bins=50, color='skyblue', edgecolor='black', alpha=0.7, density=True)
plt.title('Normalized Distribution of car Distances')
plt.xlabel('Distance (km)')
plt.ylabel('Probability')
plt.show()