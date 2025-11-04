import pandas as pd
import numpy as np

np.random.seed(42)
rows = 1200  # Total rows (600 safe + 600 ransomware)

# Simulate realistic extensions
extensions = [".exe", ".pdf", ".docx", ".jpg", ".pptx", ".zip", ".txt"]

# --- Generate safe (non-ransomware) files ---
safe = pd.DataFrame({
    "file_size": np.random.randint(20_000, 3_000_000, 600),
    "entropy": np.random.uniform(3.5, 6.5, 600),
    "num_strings": np.random.randint(200, 2000, 600),
    "non_ascii_ratio": np.random.uniform(0.05, 0.25, 600),
    "extension": [hash(np.random.choice(extensions)) % 10 for _ in range(600)],
    "label": 0
})

# --- Generate ransomware-like files ---
ransom = pd.DataFrame({
    "file_size": np.random.randint(50_000, 5_000_000, 600),
    "entropy": np.random.uniform(6.5, 8.0, 600),
    "num_strings": np.random.randint(10, 400, 600),
    "non_ascii_ratio": np.random.uniform(0.3, 0.9, 600),
    "extension": [hash(np.random.choice(extensions)) % 10 for _ in range(600)],
    "label": 1
})

# Combine both
df = pd.concat([safe, ransom], ignore_index=True)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save
df.to_csv("synthetic_dataset.csv", index=False)
print("✅ Created synthetic_dataset.csv with realistic patterns!")
print(df.head())
