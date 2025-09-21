#write a program to test if the average of the dataset [5, 7, 8. 6, 9, 10, 12] this is equal to 8 (1 sample t test )
import numpy as np
from scipy import stats

# Dataset
data = [5, 7, 8, 6, 9, 10, 12]

# Perform one-sample t-test
t_stat, p_value = stats.ttest_1samp(data, popmean=8)

# Calculate sample mean
sample_mean = np.mean(data)

# Print results
print(f"Dataset: {data}")
print(f"Sample Mean: {sample_mean:.2f}")
print(f"T-statistic: {t_stat:.4f}")
print(f"P-value: {p_value:.4f}")

# Interpret results
alpha = 0.05
if p_value < alpha:
    print("Reject the null hypothesis: The sample mean is significantly different from 8.")
else:
    print("Fail to reject the null hypothesis: The sample mean is not significantly different from 8.")