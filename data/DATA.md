# Dataset

Telecom churn dataset provided with the GCI Final Assignment (course materials).

| File | Rows | Cols | What it holds |
|---|---|---|---|
| `Client.csv` | 100,000 | 50 | Customer demographics and lifetime aggregates (one row per customer) |
| `Record.csv` | 100,000 | 51 | Behavioral features (mostly `_Mean` monthly averages), `months` tenure and the `churn` target |

Join key: `Customer_ID` (one row per customer in each file; see the notebook's join-integrity checks).

## Sources (course Google Drive)
- Final Assignment folder: https://drive.google.com/drive/folders/1ukp7rSVVg-S0BMNehL5PZniqr5qSyXZh
- Telecom data folder: https://drive.google.com/drive/folders/1p5t0MAa2D4VfDCsoQn8HcbalaW8G3jGU
- Client.csv: https://drive.google.com/file/d/1offKB41zmcBaopNIzwSnj7NJSX1LvLaT/view
- Record.csv: https://drive.google.com/file/d/1T9c2IieN7y0qLETK80jJSmqUJLiGwyi7/view
- Dataset overview doc (in the Drive folder): `ENG_Company_A_Dataset_Overview.docx`

Committed in full so the repo is self-contained (both files are under GitHub's 100 MB file limit).
