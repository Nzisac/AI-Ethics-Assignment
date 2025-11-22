**Part 1: Theoretical Understanding (30%)**

## **Q1a: Define algorithmic bias and provide two examples of how it manifests in AI systems.**

**Algorithmic bias** refers to systematic and unfair discrimination in the outcomes produced by an AI system. It occurs when the data, model design, or deployment context results in predictions or decisions that disproportionately disadvantage certain groups.

**Examples:**

1. **Biased hiring algorithms**

   * If an AI recruitment tool is trained on historical data where men were hired more often, it may learn to favor male candidates and downgrade resumes from women, even when equally qualified.

2. **Facial recognition inaccuracies**

   * Facial recognition models often perform less accurately for people with darker skin tones or women because the training data may contain fewer images of these groups.

---

## **Q1b: Explain the difference between transparency and explainability in AI. Why are both important?**

### **Transparency**

Transparency refers to **openly sharing information** about how an AI system works — including data sources, model architecture, training processes, limitations, and intended use.

### **Explainability**

Explainability focuses on **clarifying the reasoning behind a specific AI output**—why the model made a particular prediction, decision, or recommendation.

### **Why both matter**

* **Transparency** builds trust and allows external parties (regulators, developers, users) to assess risks, biases, and compliance.
* **Explainability** enables users to understand, question, and challenge individual decisions, which is essential for accountability and fairness.
* Together, they make AI systems **safer, more ethical, and easier to regulate**.

---

## **Q1c: How does GDPR (General Data Protection Regulation) impact AI development in the EU?**

GDPR significantly influences AI development through strict requirements on how personal data is collected, stored, and used. Key impacts include:

* **Data minimization**
  AI developers must only collect data that is necessary for a specific, defined purpose.

* **Right to explanation**
  Individuals can request meaningful information about automated decisions that affect them, encouraging more explainable AI models.

* **Consent requirements**
  Companies must obtain clear, informed consent before processing personal data—especially for sensitive categories (e.g., health, biometric data).

* **Accountability and compliance**
  Organizations must document their AI data practices, conduct Data Protection Impact Assessments (DPIAs), and ensure models comply with privacy protections.

* **Restrictions on automated decision-making**
  GDPR limits fully automated decisions with significant effects unless specific safeguards are in place.

Overall, GDPR promotes **privacy-preserving AI**, pushing developers to adopt ethical, transparent, and user-centered AI practices.

---
**2. Ethical Matching principles to their definitions:**

* **A) Justice → Fair distribution of AI benefits and risks.**
* **B) Non-maleficence → Ensuring AI does not harm individuals or society.**
* **C) Autonomy → Respecting users’ right to control their data and decisions.**
* **D) Sustainability → Designing AI to be environmentally friendly.**

---

# **PART 2: Case Study Analysis**

## **Case 1: Amazon’s AI Recruiting Tool That Penalized Female Candidates**

### **1. Identify the Source of Bias**

Amazon’s AI hiring model became biased against female candidates primarily due to **biased training data**. The model was trained on **10 years of historical hiring data**—data that reflected a male-dominated tech workforce. As a result:

* The algorithm learned patterns that favored men.
* Resumes containing terms associated with women (e.g., “women’s chess club”) were downgraded.
* The model reinforced historical inequalities instead of correcting them.

**In short:** The source of bias was **biased training data**, amplified by **model design choices** that allowed gender-correlated features to influence decisions.

---

### **2. Three Fixes to Make the Tool Fairer**

#### **Fix 1: Remove or neutralize gender-related features**

* Strip gender-identifying terms (e.g., women’s groups, pronouns).
* Remove proxy variables that correlate with gender (e.g., certain schools, clubs).
* Use adversarial de-biasing to force the model to ignore gender-linked signals.

#### **Fix 2: Rebalance and diversify training data**

* Include equal representation of resumes from men and women.
* Add synthetic or augmented CVs to reduce historical skew.
* Ensure datasets reflect qualified candidates across gender groups.

#### **Fix 3: Introduce human oversight and fairness constraints**

* Include a human reviewer for all borderline or automated rejections.
* Apply fairness constraints (e.g., equal opportunity across genders).
* Conduct ongoing audits to identify drift or newly emerging biases.

---

### **3. Suggest Metrics to Evaluate Fairness Post-Correction**

Use a combination of **statistical**, **performance**, and **outcome-based** fairness metrics:

#### **Metric 1: Disparate Impact Ratio (DIR)**

* Measures whether one group receives positive outcomes at similar rates as another.
* A ratio close to **1.0** indicates fairness (legal threshold ≈ **0.8**).

#### **Metric 2: Equal Opportunity / True Positive Rate Parity**

* Checks whether qualified women and men are recommended at similar rates.

#### **Metric 3: False Negative Rate (FNR) by Gender**

* Ensures the system does not disproportionately reject qualified women.

**Optional Additional Metrics:**

* **Demographic Parity** (overall recommendation rates similar across genders).
* **Calibration** (equal predicted success probability for candidates with similar qualifications).
* **Human-AI agreement rate** (whether human reviewers agree with AI outputs across groups).

---

# **PART 2: Case Study 2: Facial Recognition in Policing**

## **1. Ethical Risks**

### **a. Wrongful Arrests and Misidentification**

* Higher misidentification rates for minorities due to biased training data.
* Can lead to wrongful arrests, detainment, and inclusion in watchlists.
* Undermines public trust and disproportionately harms marginalized communities.

### **b. Privacy Violations**

* Enables mass surveillance without consent.
* Erodes citizens’ right to privacy in public and private spaces.
* Large biometric databases increase risks of breaches and misuse.

### **c. Reinforcement of Systemic Bias**

* Biased algorithms amplify existing inequalities in policing practices.
* Makes discriminatory actions appear “objective” or data-driven.

### **d. Lack of Transparency and Accountability**

* Proprietary systems make it difficult to evaluate how matches are made.
* Limited visibility prevents public or independent verification.

### **e. Chilling Effects on Civil Liberties**

* Constant monitoring discourages participation in protests or political activities.
* Impacts freedom of expression and assembly.

---

## **2. Policies for Responsible Deployment**

### **a. Strict Accuracy and Bias Testing**

* Independent audits to evaluate accuracy across demographic groups.
* Minimum fairness thresholds required before deployment.
* Public reporting of error rates by race, gender, and age.

### **b. Limited and Clear Use Cases**

* Restrict use to serious crimes and post-incident investigations.
* Ban use in protests, religious gatherings, or on minors without justification.

### **c. Human-in-the-Loop Safeguards**

* Facial recognition matches should never be used as sole probable cause.
* Require verification by trained officers using additional evidence.

### **d. Transparency and Public Oversight**

* Publish policies, audits, vendor contracts, and impact assessments.
* Create civilian oversight boards to review and monitor deployment.

### **e. Data Protection Measures**

* Limit retention of facial data to essential investigative needs.
* Use strong encryption and cybersecurity standards.
* Prohibit unauthorized sharing of biometric information.

### **f. Consent and Notification**

* Provide clear public notices where feasible.
* Engage communities, especially vulnerable groups, in reviewing policies.

### **g. Accountability and Remedies**

* Clear avenues for individuals to challenge false matches.
* Penalties for misuse by departments or vendors.
* Mandatory officer training on limitations and ethical risks.

### **h. Regular Review and Sunset Clauses**

* Require periodic reassessment of performance and impacts.
* Sunset clauses to automatically suspend use unless renewed responsibly.

---


