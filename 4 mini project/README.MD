
# Marketing Campaign Performance Reporter

## 1. Project Overview
This project analyses marketing campaign performance using Python, Streamlit, Pandas and Groq AI.

It helps users understand campaign results, compare marketing channels and generate AI-based recommendations.

## 2. Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- Groq API
- Python-dotenv

## 3. Dataset
The project uses a CSV dataset containing 115 sample marketing campaign records.

Columns:
- campaign_id
- channel
- start_date
- spend
- impressions
- clicks
- conversions

## 4. Key Features
- Upload campaign CSV files.
- Validate required columns.
- Calculate CTR, Conversion Rate, CPC and Cost Per Conversion.
- Display campaign performance charts.
- Sort campaigns by Cost Per Conversion.
- Generate AI executive summaries.
- Suggest budget changes.
- Generate a five-slide review meeting outline.
- Download AI reports.

## 5. AI Workflow
1. User uploads a CSV file.
2. Pandas validates the data.
3. Pandas calculates all KPIs.
4. Selected calculated results are sent to Groq AI.
5. Groq generates campaign insights and recommendations.
6. Users can download the generated report.

## 6. AI Model
Model: openai/gpt-oss-120b

API Provider: Groq

## 7. How to Run

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## 8. Responsible AI
- AI recommendations are suggestions, not guaranteed results.
- Pandas performs all KPI calculations.
- No confidential or personal information should be uploaded.
- Users should review AI recommendations before making decisions.

## 9. Testing
Refer to test-log.md for the test cases and results.

## 10. Dataset Source
Synthetic sample dataset created for academic project demonstration.

## 11. Deployment
The project is deployed using Streamlit Community Cloud.

**Live Application:** https://marketing-campaign-reporter-gmdq6znwgziyseht8x4cwg.streamlit.app/

The application allows users to upload campaign CSV files, view performance KPIs, analyse charts, and generate AI-powered marketing reports.
The Groq API key is securely configured using Streamlit Secrets.

## 12. Project Requirements
- Minimum dataset size: 60 campaign records.
- KPI calculations are performed using Pandas.
- Undefined KPI values are displayed as N/A.
- AI receives only the calculated campaign and channel results.
- AI does not calculate or modify KPI values.

## 13. Prompt Documentation

The AI prompt used in this project is available in:
`prompts/campaign_report_prompt.txt`

The prompt instructs the AI to:
- Generate an executive summary.
- Suggest budget shifts between channels.
- Create a five-slide review meeting outline.
- Present budget recommendations as clear bullet points.
- Use only Pandas-calculated KPI values.
## 14. Prompt Improvement and Re-testing

**Original prompt:** Asked the AI to provide budget recommendations in paragraph format.

**Prompt improvement:** Added an instruction asking the AI to present budget recommendations as clear, easy-to-understand bullet points.

**Re-testing:** Uploaded the same sample CSV and generated the AI report again using the updated prompt.

**Result:** The updated AI report presented budget recommendations in bullet-point format, making them easier to read and understand.

## 15. Testing Results
The application is tested for:
- Valid CSV upload.
- Missing required columns.
- Empty CSV files.
- Invalid file types.
- Zero impressions.
- Zero clicks.
- Zero conversions.
- KPI calculations and sorting.
- AI report generation.
- Full report download.
- Five-slide outline download.

Detailed test results are available in `test-log.md`.
## 16. Manual KPI Verification

The following calculations were verified manually using one campaign from the sample dataset.

**Input Values:**
- Spend: ₹2,137
- Impressions: 21,250
- Clicks: 531
- Conversions: 37

**Manual Calculations:**

1. CTR = (531 / 21,250) × 100 = **2.50%**
2. Conversion Rate = (37 / 531) × 100 = **6.97%**
3. Cost Per Conversion = 2,137 / 37 = **₹57.76**

The manually calculated results match the KPI formulas used by Pandas in the application.

## 17. GitHub Repository
GitHub link: https://github.com/gulzx27/github-template-kit---44110222-/tree/main

## 18. Future Improvements
- Add more campaign performance charts.
- Improve AI recommendation quality.
- Add interactive channel filters.

