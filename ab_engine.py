import numpy as np
from scipy.stats import norm

class ABTestEngine:
    def __init__(self):
        # Mock Data Storage (Redis in production)
        self.data = {
            "A": {"visitors": 0, "conversions": 0},
            "B": {"visitors": 0, "conversions": 0}
        }

    def track(self, variant, converted=False):
        self.data[variant]["visitors"] += 1
        if converted:
            self.data[variant]["conversions"] += 1

    def calculate_significance(self):
        n_A = self.data["A"]["visitors"]
        n_B = self.data["B"]["visitors"]
        x_A = self.data["A"]["conversions"]
        x_B = self.data["B"]["conversions"]

        p_A = x_A / n_A
        p_B = x_B / n_B
        
        print(f"Conversion Rate A: {p_A:.2%}")
        print(f"Conversion Rate B: {p_B:.2%}")

        # Z-Test Formula
        p_pool = (x_A + x_B) / (n_A + n_B)
        se = np.sqrt(p_pool * (1 - p_pool) * (1/n_A + 1/n_B))
        z = (p_B - p_A) / se
        p_value = 1 - norm.cdf(abs(z))
        
        print(f"P-Value: {p_value:.4f}")
        if p_value < 0.05:
            print("✅ Result is Statistically Significant!")
        else:
            print("❌ Result is likely noise.")

# Simulation
engine = ABTestEngine()
# Simulate 1000 users in A (10% conversion)
engine.data["A"] = {"visitors": 1000, "conversions": 100} 
# Simulate 1000 users in B (12% conversion)
engine.data["B"] = {"visitors": 1000, "conversions": 120}

engine.calculate_significance()