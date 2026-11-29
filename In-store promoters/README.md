# In-store Promoters: Sales-force Effectiveness with Explainable AI

**Authors:** Dhruv Lalani, Kumar Jayant

## Background

Omnichannel retail, especially in lifestyle, electronics and durables, has made the customer journey complex and nonlinear. Customers move between online and offline touchpoints, from discovery and exploration through adoption to post-purchase assurance and service. Each touchpoint influences the purchase decision and the referrals customers give to their network. A well-trained, adaptable in-store sales force matters at every level of that journey.

Sales managers and associates are usually evaluated mainly on **sales achievement**. That is a fair measure, but it shouldn't be the only one used to decide promotions, recruitment or custom upskilling programmes. Evaluating people is a multi-dimensional exercise.

This project finds the other factors (features) that shape a salesperson's professional growth and training needs, including factors that seem unrelated at first. The aim is to support intuition and traditional wisdom with statistical evidence.

<img width="468" height="327" alt="image" src="https://github.com/user-attachments/assets/c421484d-0ec5-4dff-bf4d-841db63c5a33" />

## Folder contents

| File | Description |
|---|---|
| `Effectiveness_Salesforce_and_most_important_factors_with_explainability.ipynb` | End-to-end analysis notebook, saved with outputs |
| `Employee_Performance_Imputed_Distribution.csv` | Synthetic employee dataset: 1,200 rows, 40 columns |
| `Salesforce_effectiveness_multidimensional_view_v2.docx` | Business report: findings, segment profiles and recommendations |
| `requirements.txt` | Pinned Python dependencies |
| `outputs/` | Created when the notebook runs; not committed (see `.gitignore`) |

## Dataset

Each row is one employee (`EmpNumber`). There are **31 numeric** and **8 categorical** features plus the ID, with no missing values.

- **Demographics:** Age, Gender, MaritalStatus, EducationBackground, EmpEducationLevel, DistanceFromHome
- **Role and tenure:** EmpDepartment, EmpJobRole, EmpJobLevel, TotalWorkExperienceInYears, ExperienceYearsAtThisCompany, ExperienceYearsInCurrentRole, YearsSinceLastPromotion, YearsWithCurrManager, NumCompaniesWorked
- **Engagement and satisfaction:** EmpEnvironmentSatisfaction, EmpJobSatisfaction, EmpJobInvolvement, EmpRelationshipSatisfaction, EmpWorkLifeBalance, OverTime, BusinessTravelFrequency, TrainingTimesLastYear
- **Compensation:** EmpHourlyRate, EmpLastSalaryHikePercent, Salary per Annum
- **Sales performance:** average engagements and demos per day, interaction time per customer, sales per day, sales value, customer feedback, conversion rate, % of sales from high-value products, interactions per customer, product knowledge score, male-vs-female customers attended
- **Outcomes:** PerformanceRating, Attrition

## Methodology

The dataset has no ground-truth label for an "effective" salesperson, so the notebook first creates **pseudo-labels** with unsupervised clustering. It then uses supervised models and explainability tools to find the features that drive those labels.

1. **Data loading and checks:** dataset overview, missing-value check, and a correlation check. No feature pairs have |r| > 0.9, so all features are kept.
2. **Clustering (pseudo-labels):** numeric features are standardised, then **K-Prototypes** clusters numeric and categorical features together.
   - Neither the elbow curve nor the silhouette analysis gives a clear-cut answer: silhouette scores are low for every k, and k = 2 scores highest.
   - **k = 3** is chosen for interpretability. The clusters contain 348, 512 and 340 employees.
3. **Statistical validation:** an OLS regression of the cluster ID on all numeric features (R² = 0.67, F-test p ≈ 4e-254), plus Type I and Type II **ANOVA**. The **12 features with p ≤ 0.06** are carried forward.
4. **Model dataset:** the significant numeric features (scaled) are combined with the categorical features. Binary and ordinal-like columns are label-encoded; Gender, MaritalStatus and EmpDepartment are one-hot encoded. The data is split 90/10 with stratification.
5. **Feature importance across models:** Random Forest, Gradient Boosting, Extra Trees, Logistic Regression and Decision Tree are trained on the pseudo-labels. Their normalised feature importances are compared in a consolidated rank table.
6. **Stacking ensemble:** Logistic Regression, KNN, Random Forest, Gradient Boosting and AdaBoost are stacked, and a Logistic Regression meta-learner combines their predictions.
7. **Explainability:** **SHAP** `KernelExplainer` explains the stacking model, with 100 background rows and 100 explained test rows, and produces per-cluster summary plots.

## Results

### Segments found

| Cluster | Size | Profile |
|---|---|---|
| 0: Long-tenured loyalists | 348 | Age ~41, ~18 years' experience, ~14 years at this company, 2.3 previous employers, highest job level, **~5.5 years since last promotion** |
| 1: Early-career | 512 | Age ~30, ~6 years' experience, 1.5 previous employers, lowest job level, highest average performance rating |
| 2: Experienced job-movers | 340 | Age ~43, ~13 years' experience but only ~4 years at this company, **4.8 previous employers**, recently promoted |

Sales metrics (sales per day, sales value, conversion rate, customer feedback) and salary are **almost identical across the three segments**. The segmentation is driven by career history, not by sales output.

### Model performance (test set, 120 employees)

| Model | Train accuracy | Test accuracy |
|---|---|---|
| Logistic Regression | 0.956 | **0.933** |
| Stacking Ensemble | 0.976 | 0.925 |
| Extra Trees | 0.996 | 0.917 |
| Random Forest | 1.000 | 0.917 |
| Gradient Boosting | 1.000 | 0.892 |
| Decision Tree | 0.994 | 0.817 |

### Most important features

All five models rank the same seven tenure and career-history features at the top:

1. `NumCompaniesWorked` (mean rank 2.2)
2. `ExperienceYearsInCurrentRole` (2.4)
3. `TotalWorkExperienceInYears` (2.4)
4. `Age` (3.6)
5. `YearsSinceLastPromotion` (5.6)
6. `ExperienceYearsAtThisCompany` (6.6)
7. `YearsWithCurrManager` (6.6)

In the tree-based models, these 6–7 features account for **80% of total importance**. `EmpHourlyRate`, `DistanceFromHome`, `PerformanceRating` and `EmpJobRole` follow with much smaller contributions.

### Explainability (SHAP)

SHAP analysis of the stacking ensemble independently confirms the same seven features as the dominant drivers. It also shows the direction of each effect:
- **Cluster 0:** long time in the current role, with the current manager and since the last promotion.
- **Cluster 1:** low total experience, younger age and few previous employers.
- **Cluster 2:** many previous employers, combined with older age and short tenure at the company.

### Implications

- **Recruitment:** career history (number of previous employers, tenure pattern) distinguishes employee types far more than demographics or sales figures do. That makes it a practical screening signal.
- **Promotion and retention:** the long-tenured segment has gone ~5.5 years without a promotion. This group is a candidate for career-path reviews before disengagement or attrition sets in.
- **Upskilling:** the early-career segment is the largest and has the highest performance ratings. It's the natural focus for structured development programmes.
- **Caveat:** the labels are cluster assignments, not measured effectiveness, and the data is synthetic. The findings describe how employees *group*, not what *causes* performance.

## How to run

Locally (tested with Python 3.12):

```bash
# from this folder
python -m venv .venv
# Windows: .venv\Scripts\activate    |    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace Effectiveness_Salesforce_and_most_important_factors_with_explainability.ipynb
# or open it interactively in Jupyter / VS Code
```

To run on Google Colab:
1. Upload the notebook and the CSV to `/content`.
2. Uncomment the `pip install` line in section 1.1.
3. Choose **Run all**.

**Run time:** about 16 minutes on a laptop CPU. Roughly 14 minutes of that is the SHAP KernelExplainer step in section 8. Reduce `SHAP_SAMPLE_SIZE` in the configuration cell for a quicker run.

**Reproducibility:** all random processes (clustering, train/test split, models, SHAP sampling) are seeded through `RANDOM_STATE` in the configuration cell.
