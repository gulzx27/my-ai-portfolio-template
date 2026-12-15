# Marketing Campaign Reporter - Test Log

| No. | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Upload valid CSV | Data displayed | Data displayed successfully | Pass |
| 2 | Upload empty CSV | Error displayed|Unable to read empty CSV file| Pass |
| 3 | Missing campaign_id | Error displayed | Missing columns:campaign_id | Pass |
| 4 | Missing channel | Error displayed | Missing columns: channel | Pass |
| 5 | Zero clicks | N/A for CTR-dependent KPIs | CTR = 0%, other dependent KPIs = N/A | Pass |
| 6 | Zero impressions | N/A for CTR | CTR=N/A| Pass |
| 7 | Zero spend | CPC and cost per conversion are zero when denominators are positive |CPC = 0, Cost per Conversion = 0  | Pass|
| 8 | Upload wrong file type | File rejected | TXT file rejected ;CSV required| Pass |
| 9 | Generate AI report | AI report displayed | AI report generated successfully | Pass |
| 10 | Download report | Markdown file downloaded | Report downloaded successfully | Pass |
| 11 | Sort KPI table | Lowest cost per conversion first |Numeric values sorted in ascending order; N/A displayed at the bottom | Pass|
| 12 | Download slide outline | Slide outline file downloaded | Slide outline downloaded successfully | Pass |