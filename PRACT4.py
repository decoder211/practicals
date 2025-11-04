#PRACT4
import numpy as np

def central_tendency_ungrouped(data):
    data = np.array(data)
    mean = np.mean(data)
    median = np.median(data)
    # Mode using NumPy: returns smallest mode if multiple
    counts = np.bincount(data)
    mode = np.argmax(counts) if np.all(data == data.astype(int)) else "Use scipy for float mode"

    return {
        "Mean": mean,
        "Median": median,
        "Mode": mode
    }

# Dataset 1: Monthly Sales
monthly_sales = [120, 135, 150, 160, 170, 180, 200, 210, 220, 240, 230, 250]
print("Monthly Sales:", central_tendency_ungrouped(monthly_sales))

# Dataset 2: Product Prices
product_prices = [150, 200, 180, 220, 250, 240, 230, 210, 190, 200]
print("Product Prices:", central_tendency_ungrouped(product_prices))

def central_tendency_grouped(class_ranges, frequencies):
    midpoints = np.array([(low + high) / 2 for (low, high) in class_ranges])
    frequencies = np.array(frequencies)
    total_freq = np.sum(frequencies)

    # Mean
    mean = np.sum(midpoints * frequencies) / total_freq

    # Median (approximate)
    cumulative = np.cumsum(frequencies)
    median_class_index = np.where(cumulative >= total_freq / 2)[0][0]
    l = class_ranges[median_class_index][0]
    f = frequencies[median_class_index]
    cf = cumulative[median_class_index - 1] if median_class_index > 0 else 0
    h = class_ranges[median_class_index][1] - class_ranges[median_class_index][0]
    median = l + ((total_freq / 2 - cf) / f) * h

    # Mode (approximate)
    modal_index = np.argmax(frequencies)
    l = class_ranges[modal_index][0]
    f1 = frequencies[modal_index]
    f0 = frequencies[modal_index - 1] if modal_index > 0 else 0
    f2 = frequencies[modal_index + 1] if modal_index < len(frequencies) - 1 else 0
    h = class_ranges[modal_index][1] - class_ranges[modal_index][0]
    mode = l + ((f1 - f0) / ((f1 - f0) + (f1 - f2))) * h if (f1 - f0 + f1 - f2) != 0 else "No mode"

    return {
        "Mean": mean,
        "Median": median,
        "Mode": mode
    }

# Dataset 3: Weekly Customer Visits
visits_ranges = [(150,159), (160,169), (170,179), (180,189)]
visits_freq = [2, 3, 3, 2]
print("Weekly Visits:", central_tendency_grouped(visits_ranges, visits_freq))

# Dataset 4: Daily Production
production_ranges = [(450,470), (470,490), (490,510), (510,530), (530,550)]
production_freq = [2, 4, 3, 3, 2]
print("Daily Production:", central_tendency_grouped(production_ranges, production_freq))