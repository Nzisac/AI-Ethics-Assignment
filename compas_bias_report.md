

# PART 3 **Bias and Fairness Analysis of the COMPAS Recidivism Dataset**

## **1. Introduction**

Algorithmic fairness is an essential concern in criminal justice systems, where automated tools influence bail, sentencing, and parole decisions. This analysis examines **racial bias** within the COMPAS recidivism dataset using the AIF360 fairness toolkit. The COMPAS dataset includes risk predictions for individuals and a target label indicating whether they reoffended within two years. The goal is to assess whether outcomes differ significantly between the **privileged group (race = 1)** and the **unprivileged group (race = 0)**.

---

## **2. Methodology**

Using AIF360’s `CompasDataset`, we computed fairness metrics including:

* **Base Rates**: Probability of receiving a favorable outcome (no recidivism).
* **Statistical Parity Difference (SPD)**: Difference in favorable outcome rates between groups.
* **Disparate Impact (DI)**: Ratio of favorable outcomes (unprivileged ÷ privileged).

Visualization using `matplotlib` was added to illustrate disparities more clearly. The analysis focuses specifically on **race-based fairness**, one of the key protected attributes in COMPAS.

---

## **3. Results and Visualizations**

### **3.1 Favorable Outcome Rate by Race Group**

**chart1_favorable_rates**
This bar chart compares the probability of receiving a favorable outcome ("low risk") between the two race groups. The unprivileged group has a favorable outcome rate of approximately **0.51**, while the privileged group shows a higher rate of approximately **0.61**.
![Favorable Outcome Rate by Race Group](chart1_favorable_rates.png)

**Interpretation:**
The privileged group is nearly **10 percentage points more likely** to be labeled as "low risk." This highlights a meaningful disparity, suggesting underlying racial bias.

---

### **3.2 Disparity in Favorable Outcomes (Statistical Parity Difference)**

**chart2_spd**

The Statistical Parity Difference (SPD) represents the difference in favorable outcomes:
[
\text{SPD} = P(\text{Favorable}|\text{Unprivileged}) - P(\text{Favorable}|\text{Privileged})
]
Here, SPD ≈ **–0.097**, indicating that the unprivileged group is almost **10% less likely** to receive favorable outcomes.

![Disparity in Favorable Outcomes](chart2_spd.png)

**Interpretation:**
A value of 0 signifies perfect fairness. The negative value demonstrates disadvantage for the unprivileged group. Although slightly below the common –0.10 concern threshold, the disparity remains significant.

---

### **3.3 Disparate Impact (Ratio of Favorable Outcomes)**

**chart3_disparate_impact.png**
Disparate Impact (DI) measures the ratio of favorable rates:
[
\text{DI} = \frac{P(\text{Favorable}|\text{Unprivileged})}{P(\text{Favorable}|\text{Privileged})}
]
With DI ≈ **0.84**, the unprivileged group receives favorable outcomes at **84% the rate** of the privileged group.

![Disparate Impact](chart3_disparate_impact.png)

**Interpretation:**
A DI of 1.0 represents equal treatment, while values below 0.80 typically indicate significant adverse impact. A DI of 0.84 is borderline and reinforces the presence of meaningful racial disparities.

---

## **4. Conclusion**

The fairness evaluation reveals **consistent disadvantages** for the unprivileged racial group across all metrics. Although the dataset does not show extremely severe bias (e.g., DI < 0.80), the disparities are still **substantial and concerning**. The unprivileged group is less likely to receive favorable classifications and faces measurable disadvantages in risk prediction outcomes.

These findings emphasize the need for continued scrutiny of algorithmic tools in criminal justice settings and highlight the importance of applying fairness-aware modeling techniques—such as reweighting, adversarial debiasing, or post-processing adjustments—to reduce discriminatory effects.

---
# PART 4 ** Ethical Reflection **

For my future project—a platform that helps rural Kenyan youth find scholarships and career opportunities—I want to make sure the AI behind it is used responsibly. This starts with checking the data for bias, especially since rural communities are often under-represented. I’ll also make the recommendations easy to understand by explaining why a certain scholarship or path is suggested. Because users will enter personal information, I’ll be careful to protect their privacy and collect only what’s necessary. Most importantly, I’ll keep the system open to feedback from students, teachers, and community partners so it stays fair, helpful, and aligned with their real needs.



