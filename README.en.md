# Credit Scoring: Predicting Default on Online Loans

[Baca dalam bahasa Indonesia](README.md)

An end-to-end data science project, from raw data to a business decision: which applicants are safe to approve, where to set the score cutoff, and what reasons can be given to an applicant who is declined.

| Results on 50,000 loans issued in 2015, not used to train the model | |
|---|---|
| Model | A 14-feature scorecard (WOE + logistic regression), Gini 0.335. The FICO credit score alone reaches 0.204 |
| Decision rule | Approve scores of 526 and above, which means a default probability of at most 21.8% |
| Risk | Declining 13% of applicants lowers the default rate from 14.6% to 12.6% and the principal lost by 24% |
| Profit | Up 19%, assuming funding and operating costs of 5% of principal |

![Left: score distributions of repaid and defaulted loans. Right: the actual default rate falls steadily as the score rises](hasil/05_skor_dan_gagal_bayar.png)

*Left: scores of borrowers who repaid (blue, "lancar") and who defaulted (orange, "gagal bayar"). Right: the default rate falls from 34.8% for scores below 500 to 3.2% for scores of 650 and above. Orange dots are the default probabilities the scorecard predicted.*

![Left: score PSI per quarter stays far below 0.1. Right: actual defaults rise above predicted defaults from mid-2014](hasil/06_pemantauan.png)

*Left: the applicant profile barely changed (PSI). Right: actual defaults (orange) still rose above the predictions (blue). The shaded area is 2015.*

The notebook, code comments, chart labels, and scorecard spreadsheet are in Indonesian. This page covers the main results in English.

## Findings and key decisions

- **The data was split by time, not at random.** The model learned from 2013–2014 loans and was tested on 2015 loans, the way a model is used in practice.
- **Columns that leak the answer were removed.** One column alone (`last_fico_range_low`) gives an AUC of 0.91, because it is only filled in after the borrower has already fallen behind.
- **The cutoff is based on the money actually received and lost.** One defaulted loan wipes out the profit from 3.6 repaid loans.
- **Standard monitoring was not enough.** The applicant profile barely changed (quarterly PSI never exceeded 0.018), but defaults rose in 2015, so losses were underestimated by 14%.
- **LendingClub's own grades leave some risk unpriced.** Within grade C the interest rate is about 13% for everyone, yet the default rate is 23% for the lowest-scoring third and 15% for the highest-scoring third.
- **A more complex model was tested, then not chosen.** Gradient boosting would add about 5% more profit, but its decisions are hard to explain to applicants.

## Repository contents

| File | Contents |
|---|---|
| `credit_scoring.ipynb` | Main notebook, saved with its outputs so it can be read without running it |
| `hasil/scorecard.xlsx` | The model itself, as a points table that can be used without Python |
| `hasil/` | Results: 8 charts and summary metrics |
| `siapkan_data.py` | Draws a sample of 150,000 loans from the raw LendingClub data into the `data/` folder |

**Techniques:** pandas, vintage analysis, out-of-time validation, WOE and IV, monotonic binning, logistic regression, points scaling, Gini and KS, bootstrap confidence intervals, gradient boosting as a benchmark, PSI, expected loss (PD × EAD × LGD), and break-even analysis.

## How to run

Every library used here already comes with Anaconda, so there is nothing to install.

1. Open **Anaconda Prompt** from the Start Menu and go to the project folder:
   ```
   cd "path\to\credit-scoring"
   ```
2. If there is no `data/` folder yet, create the sample first. This is needed only once and reads 392 MB from the internet:
   ```
   python siapkan_data.py
   ```
   The folder is not on GitHub because the license of the data is unclear.
3. Open the notebook with `jupyter notebook credit_scoring.ipynb`, then choose **Run > Run All Cells**. It takes about half a minute on a 4-core machine and may take several minutes on a laptop.

With **VS Code**: File > Open Folder, open `credit_scoring.ipynb`, click **Select Kernel** at the top right, choose **Python Environments**, then `base`, and click **Run All**.

Without Anaconda: `pip install -r requirements.txt`. With a different scikit-learn version the gradient boosting figures may shift slightly, while the scorecard figures stay the same.

## Scoring an applicant in Excel

Open `hasil/scorecard.xlsx`. Start from **570 points**, then add the points (`poin`) for the group (`kelompok`) the applicant falls into for each feature (`fitur`). A total of 526 or more is approved. For numeric features, the upper bound belongs to the group: a FICO score of 688 falls into `672 – 688`. The group `kosong` means the value is missing.

## Limitations

- The data only contains applicants LendingClub **already approved**, so nothing is known about how declined applicants would have behaved.
- The test is not fully realistic. Loans issued in 2014 only finished in 2017, so this exact model could not have been built at the start of 2015.
- The data comes from the United States, so the points cannot be used directly in Indonesia.
- The 5% cost is an assumption, and fairness between groups of people could not be tested because the data does not include them.

Details are in section 13 of the notebook, including how the method could be adapted for Indonesia.

## Data source

LendingClub, accepted loans from 2007 to 2018, from the [public H2O.ai copy](https://h2o-public-test-data.s3.amazonaws.com/bigdata/laptop/lending-club/accepted_2007_to_2018Q4.csv.gz) (392 MB). The same data is available on [Kaggle](https://www.kaggle.com/datasets/wordsforthewise/lending-club). Used here for learning, not for commercial purposes.
