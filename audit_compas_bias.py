import pandas as pd
from aif360.metrics import BinaryLabelDatasetMetric
import numpy as np
from aif360.datasets import CompasDataset
import matplotlib.pyplot as plt
import numpy as np

# 1. Load COMPAS dataset from AIF360
compas_df = CompasDataset()

print("Label name:", compas_df.label_names)
print("Favorable label:", compas_df.favorable_label)
print("Unfavorable label:", compas_df.unfavorable_label)
print("=== Basic dataset info ===")
print("Number of samples:", compas_df.features.shape[0])
print("Features shape:", compas_df.features.shape)
print("Protected attributes:", compas_df.protected_attribute_names)

# 2. Define privileged and unprivileged groups
privileged_groups = [{'race': 1}]
unprivileged_groups = [{'race': 0}]

# 3. Create fairness metrics object on the original dataset
metric = BinaryLabelDatasetMetric(
    compas_df,
    unprivileged_groups=unprivileged_groups,
    privileged_groups=privileged_groups
)

print("\n=== Fairness metrics on original COMPAS labels ===")
spd = metric.statistical_parity_difference()
di = metric.disparate_impact()
print("Statistical Parity Difference (unpriv - priv):", spd)
print("Disparate Impact (unpriv / priv):", di)

# Additional stats
unpriv_pos_rate = metric.base_rate(privileged=False)
priv_pos_rate = metric.base_rate(privileged=True)
print("\nBase rate of favorable outcome (e.g., 'low risk'):")
print("  Unprivileged group:", unpriv_pos_rate)
print("  Privileged group:  ", priv_pos_rate)

# === Visualization: Disparity in Favorable (Positive) Outcomes ===

# === 1. Favorable outcome rates by group ===
groups = ['Unprivileged (race=0)', 'Privileged (race=1)']
base_rates = [unpriv_pos_rate, priv_pos_rate]

plt.figure(figsize=(8, 5))
bars = plt.bar(groups, base_rates)
plt.title("Favorable Outcome Rate by Race Group (COMPAS)")
plt.ylabel("P(Favorable Outcome)")
plt.ylim(0, 1)

# Add value labels
for bar, value in zip(bars, base_rates):
    plt.text(bar.get_x() + bar.get_width()/2,
             value + 0.01,
             f"{value:.3f}",
             ha='center', va='bottom')

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("chart1_favorable_rates.png")
plt.show()

# === 2. Disparity in favorable outcomes (SPD) ===
plt.figure(figsize=(6, 5))
plt.bar(['Disparity (Unpriv - Priv)'], [spd])
plt.axhline(0, linestyle='--')
plt.title("Disparity in Favorable Outcomes (Statistical Parity Difference)")
plt.ylabel("Difference in P(Favorable)")
plt.text(0,
         spd + (0.01 if spd >= 0 else -0.05),
         f"{spd:.3f}",
         ha='center',
         va='bottom' if spd >= 0 else 'top')

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("chart2_spd.png")
plt.show()

# === 3. Disparate Impact (ratio) ===
plt.figure(figsize=(6, 5))
plt.bar(['Disparate Impact\n(Unpriv / Priv)'], [di])
plt.axhline(1.0, linestyle='--')  # perfect parity reference
plt.title("Disparity in Favorable Outcomes (Disparate Impact)")
plt.ylabel("Ratio of P(Favorable)")
plt.text(0, di + 0.01, f"{di:.3f}", ha='center', va='bottom')

plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig("chart3_disparate_impact.png")
plt.show()


