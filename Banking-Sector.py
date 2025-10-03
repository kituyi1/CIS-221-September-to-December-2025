import numpy as np
transaction_volumes = np.array([
    [500, 520, 550, 600, 580, 610],
    [300, 310, 325, 305, 330, 340],
    [700, 715, 750, 780, 800, 820],
    [450, 460, 480, 500, 490, 510]
])
print("1. Transaction Volumes Array:\n", transaction_volumes)
total_transactions_per_branch = np.sum(transaction_volumes, axis=1)
print("\n2. Total Transactions Per Branch:\n", total_transactions_per_branch)
highest_branch_index = np.argmax(total_transactions_per_branch)
highest_branch = highest_branch_index + 1
print(f"\n3. Branch with Highest Total Transactions: Branch {highest_branch} (Total: {total_transactions_per_branch[highest_branch_index]})")
average_monthly_volume_all = np.mean(transaction_volumes)
print(f"\n4. Average Monthly Transaction Volume (All Branches): {average_monthly_volume_all:.2f}")
reshaped_array = transaction_volumes.reshape(3, 8)
print("\n5. Reshaped Array (3x8):\n", reshaped_array)
print("\nImplications of Reshaping to 3x8:")
print("The original structure (4 branches $\\times$ 6 months) is lost. The 24 data points are simply reordered row-by-row into 3 rows and 8 columns. This new arrangement is likely meaningless in this financial context unless the 3 rows and 8 columns represent new, defined business dimensions (e.g., 3 Regions $\\times$ 8 Quarters). For transaction analysis, a random reshape compromises the interpretability of the data.")