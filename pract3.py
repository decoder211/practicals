#PRACTICAL 3
import numpy as np

def ungrouped_dispersion(data):
    data = np.array(data)
    range_val = np.max(data) - np.min(data)
    q1 = np.percentile(data, 25)
    q3 = np.percentile(data, 75)
    quartile_deviation = (q3 - q1) / 2
    mean = np.mean(data)
    mean_deviation = np.mean(np.abs(data - mean))
    std_dev = np.std(data)
    cv = (std_dev / mean) * 100

    return {
        "Range": range_val,
        "Quartile Deviation": quartile_deviation,
        "Mean Deviation": mean_deviation,
        "Standard Deviation": std_dev,
        "Coefficient of Variation (%)": cv
    }

# Dataset 1: Employee Salaries
salaries = [30000, 32000, 35000, 36000, 38000, 40000, 42000, 45000, 48000]
print("Employee Salaries:", ungrouped_dispersion(salaries))

# Dataset 2: Student Marks
marks = [45, 50, 55, 60, 62, 65, 68, 70, 72]
print("Student Marks:", ungrouped_dispersion(marks))

def grouped_dispersion(class_ranges, frequencies):
    midpoints = np.array([(low + high) / 2 for (low, high) in class_ranges])
    frequencies = np.array(frequencies)
    total_freq = np.sum(frequencies)

    mean = np.sum(midpoints * frequencies) / total_freq
    variance = np.sum(frequencies * (midpoints - mean) ** 2) / total_freq
    std_dev = np.sqrt(variance)
    cv = (std_dev / mean) * 100

    return {
        "Mean": mean,
        "Standard Deviation": std_dev,
        "Coefficient of Variation (%)": cv
    }

# Dataset 3: Weekly Sales
sales_ranges = [(120,140), (140,160), (160,180), (180,200), (200,220), (220,240)]
sales_freq = [2, 1, 2, 1, 2, 2]
print("Weekly Sales:", grouped_dispersion(sales_ranges, sales_freq))

# Dataset 4: Daily Temperatures
temp_ranges = [(30,32), (32,34), (34,36), (36,38), (38,40)]
temp_freq = [2, 4, 4, 3, 1]
print("Daily Temperatures:", grouped_dispersion(temp_ranges, temp_freq))

# Dataset 5: Product Prices
price_ranges = [(150,180), (180,210), (210,240), (240,270), (270,280)]
price_freq = [2, 3, 2, 3, 2]
print("Product Prices:", grouped_dispersion(price_ranges, price_freq))