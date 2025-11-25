Part 1: Theoretical Understanding (30%)
1. Short Answer Questions
Q1: Define algorithmic bias and provide two examples
Algorithmic bias refers to systematic and unfair discrimination embedded in AI systems that produces prejudiced outcomes against certain groups. This occurs when algorithms perpetuate or amplify existing societal biases, often due to biased training data, flawed design choices, or inadequate testing.
Two examples:

Credit scoring systems: Algorithms denying loans to qualified applicants from certain zip codes, effectively discriminating based on geographic proxies for race and socioeconomic status, even without directly using protected characteristics.
Healthcare risk prediction: Algorithms that allocate medical resources based on historical healthcare spending rather than actual health needs, systematically underestimating illness severity in Black patients who historically received less care due to systemic barriers.

Q2: Explain the difference between transparency and explainability in AI
Transparency refers to openness about an AI system's existence, purpose, data sources, and operational processes. It answers questions like: What data was used? Who developed it? What is its intended purpose? Transparency is about disclosure and accountability at the system level.
Explainability (or interpretability) refers to the ability to understand how an AI system arrives at specific decisions. It provides insight into the model's internal logic, feature importance, and decision pathways for individual predictions.
Why both are important:

Transparency builds trust, enables oversight, and allows stakeholders to assess whether an AI system should be used at all.
Explainability enables debugging, helps identify bias in specific decisions, supports appeals processes, and allows domain experts to validate that the model's reasoning aligns with established knowledge.

Without transparency, we don't know what to scrutinize. Without explainability, we can't understand or contest individual decisions.
Q3: How does GDPR impact AI development in the EU?
GDPR significantly shapes AI development through several key requirements:

Right to explanation: Individuals have the right to meaningful information about automated decision-making logic, requiring explainable AI systems for consequential decisions.
Data minimization: AI systems must collect and process only necessary data, limiting indiscriminate data harvesting for model training.
Purpose limitation: Data collected for one purpose cannot be repurposed for AI training without explicit consent.
Right to object: Individuals can challenge and opt-out of automated decisions, requiring human oversight mechanisms.
Privacy by design: AI systems must incorporate privacy protections from inception, not as afterthoughts.
Data protection impact assessments: Required for high-risk AI applications, forcing proactive risk evaluation.

2. Ethical Principles Matching

A) Justice → Fair distribution of AI benefits and risks
B) Non-maleficence → Ensuring AI does not harm individuals or society
C) Autonomy → Respecting users' right to control their data and decisions
D) Sustainability → Designing AI to be environmentally friendly


Part 2: Case Study Analysis (40%)
Case 1: Biased Hiring Tool
1. Identify the source of bias:
The primary source of bias was training data: Amazon trained the model on resumes submitted over a 10-year period, predominantly from male candidates in a male-dominated tech industry. The model learned to associate male-correlated patterns (e.g., attendance at all-male colleges, use of masculine-coded language, terms like "executed" vs. "assisted") with successful hires, thereby penalizing female candidates.
Secondary issues included:

Model design: The lack of fairness constraints allowed the model to optimize purely for pattern matching without considering equity.
Inadequate testing: Insufficient evaluation across demographic groups before deployment.

2. Three fixes to make the tool fairer:
Fix 1: Diverse and Debiased Training Data

Rebalance the training dataset to include equal representation across genders and other protected characteristics
Remove gender-identifying information (names, pronouns, gendered organizations)
Apply data augmentation techniques to create synthetic examples that reduce correlation between protected attributes and outcomes
Source historical data from companies with proven equitable hiring practices

Fix 2: Fairness-Aware Model Architecture

Implement adversarial debiasing where a secondary network tries to predict protected attributes from the model's internal representations, training the main model to resist this
Add fairness constraints during training (e.g., demographic parity or equalized odds constraints)
Use regularization techniques that penalize the model for learning gender-correlated features
Employ ensemble methods that combine multiple models trained on different demographic subgroups

Fix 3: Human-in-the-Loop Design

Redesign the tool as a decision-support system rather than an autonomous decision-maker
Implement mandatory human review for all candidates, with the AI providing supplementary insights only
Provide recruiters with explanations highlighting which resume features influenced scores
Create structured feedback mechanisms where recruiters can flag biased recommendations to continuously improve the system

3. Metrics to evaluate fairness post-correction:
Demographic Parity Metrics:

Selection Rate Parity: Compare acceptance rates across gender groups (should be within 5-10% of each other)
Statistical Parity Difference: Measure the difference in probability of positive outcomes between groups

Predictive Performance Metrics:

Equalized Odds: Ensure equal true positive rates and false positive rates across groups
Equal Opportunity: Ensure equal true positive rates (qualified candidates identified at equal rates regardless of gender)
Predictive Parity: Ensure positive predictive value is equal across groups

Intersectional Metrics:

Evaluate fairness across intersectional identities (e.g., women of color, older female candidates)
Monitor disparate impact ratios (should be ≥0.8 according to the "four-fifths rule")

Ongoing Monitoring:

Track hire-to-interview ratios by demographic group monthly
Conduct regular audits comparing AI recommendations to actual hiring outcomes
Survey candidates about perceived fairness in the process

Case 2: Facial Recognition in Policing
1. Ethical risks:
Wrongful Arrests and Misidentification:

Higher false positive rates for minorities lead to innocent people being detained, interrogated, or arrested
Creates psychological trauma, reputational harm, and can result in lost employment or other life disruptions
Disproportionately impacts already over-policed communities, compounding systemic injustice

Privacy Violations:

Mass surveillance capabilities enable tracking individuals' movements without warrant or consent
Chills free speech and assembly rights as people avoid protests or gatherings fearing identification
Creates permanent, searchable records of individuals' locations and associations

Erosion of Due Process:

Over-reliance on algorithmic "evidence" that may lack scientific rigor
Difficulty challenging technical evidence in court, especially for defendants with limited resources
Presumption of algorithmic objectivity when systems are demonstrably biased

Accountability Gaps:

Proprietary algorithms prevent independent scrutiny and verification
Unclear liability when errors occur (police, vendor, or algorithm?)
Limited recourse for victims of misidentification

Social Trust Erosion:

Deepens mistrust between minority communities and law enforcement
Creates perception of two-tiered justice system with technological discrimination

2. Policies for responsible deployment:
Pre-Deployment Requirements:

Independent accuracy audits: Mandate third-party testing across demographic groups with public reporting of disparate error rates before any procurement
Minimum accuracy thresholds: Prohibit use if false positive rates exceed defined limits or if disparate impact ratios fall below 0.9
Use case restrictions: Limit to identification of specific suspects in serious crimes; prohibit real-time mass surveillance and use at protests

Operational Safeguards:

Human verification requirement: Facial recognition must never be sole basis for arrest; require independent corroborating evidence
Transparency protocols: Notify individuals when facial recognition is used against them; provide access to images and match scores
Warrant requirements: Require judicial authorization for facial recognition searches except in emergency circumstances
Temporal and geographic limits: Restrict how long data can be retained and where systems can be deployed

Accountability Mechanisms:

Public registries: Maintain publicly accessible records of when and where systems are used
Impact assessments: Conduct quarterly audits of demographic disparities in who is flagged by systems
Civilian oversight boards: Empower community representatives to review policies and access usage data
Remediation rights: Create clear pathways for individuals to challenge misidentifications and expunge records

Technical Standards:

Bias testing protocols: Require ongoing validation on diverse, representative datasets
Explainability requirements: Systems must provide confidence scores and reasoning that can be examined in court
Data quality standards: Establish minimum resolution, lighting, and angle requirements for input images