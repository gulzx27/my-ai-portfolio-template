
import streamlit as st
import pandas as pd
import plotly.express as px
from groq import Groq
import os
from dotenv import load_dotenv

# Page settings
st.set_page_config(
    page_title="Marketing Campaign Reporter",
    page_icon="📊",
    layout="wide"
)

# Load API key
load_dotenv()

st.title("📊 Marketing Campaign Performance Reporter")
st.write("Upload your campaign data and analyse its performance.")

# Upload CSV file
uploaded_file = st.file_uploader(
    "Upload your campaigns CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        # Required columns
        required_columns = [
            "campaign_id", "channel", "start_date",
            "spend", "impressions", "clicks", "conversions"
        ]

        missing_columns = [
            col for col in required_columns if col not in df.columns
        ]

        if missing_columns:
            st.error(f"Missing columns: {missing_columns}")

        elif df.empty:
            st.error("The uploaded CSV file is empty.")

        else:
            # Check numeric columns
            numeric_columns = [
                "spend", "impressions", "clicks", "conversions"
            ]

            for col in numeric_columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

            if df[numeric_columns].isna().any().any():
                st.error("Some numeric columns contain invalid or empty values.")

            else:
                st.success("CSV uploaded successfully!")

                if len(df) < 60:
                    st.warning("The dataset should contain at least 60 rows.")

                # Show uploaded data
                st.subheader("Campaign Data Preview")
                st.dataframe(df)

                # Calculate KPIs using Pandas
                df["CTR (%)"] = (
                    df["clicks"] /
                    df["impressions"].replace(0, float("nan"))
                ) * 100

                df["Conversion Rate (%)"] = (
                    df["conversions"] /
                    df["clicks"].replace(0, float("nan"))
                ) * 100

                df["CPC"] = (
                    df["spend"] /
                    df["clicks"].replace(0, float("nan"))
                )

                df["Cost Per Conversion"] = (
                    df["spend"] /
                    df["conversions"].replace(0, float("nan"))
                )

                kpi_columns = [
                    "CTR (%)",
                    "Conversion Rate (%)",
                    "CPC",
                    "Cost Per Conversion"
                ]

                df[kpi_columns] = df[kpi_columns].round(2)

                # Sort campaigns by cost per conversion
                sorted_df = df.sort_values(
                    by="Cost Per Conversion",
                    ascending=True,
                    na_position="last"
                )

                # Display KPIs
                st.subheader("Campaign Performance KPIs")

                display_df = sorted_df.copy()
                st.dataframe(
                     display_df.style.format(na_rep="N/A")
                )

                # Campaign performance charts
                st.subheader("📈 Campaign Performance Charts")

                # Total spend by channel
                spend_data = df.groupby(
                    "channel", as_index=False
                )["spend"].sum()

                fig1 = px.bar(
                    spend_data,
                    x="channel",
                    y="spend",
                    title="Total Spend by Channel",
                    color="channel"
                )

                st.plotly_chart(fig1, use_container_width=True)

                # Total conversions by channel
                conversion_data = df.groupby(
                    "channel", as_index=False
                )["conversions"].sum()

                fig2 = px.bar(
                    conversion_data,
                    x="channel",
                    y="conversions",
                    title="Total Conversions by Channel",
                    color="channel"
                )

                st.plotly_chart(fig2, use_container_width=True)

                # AI campaign report
                st.subheader("🤖 AI Campaign Insights")

                if st.button("Generate AI Report"):

                    api_key = os.getenv("GROQ_API_KEY")

                    if not api_key:
                        try:
                            api_key = st.secrets["GROQ_API_KEY"]
                        except Exception:
                            api_key = None

                    if not api_key:
                        st.error("Groq API key not found. Check your .env file.")

                    else:
                        try:
                            client = Groq(api_key=api_key)
                            # Find best and worst campaigns
                            best = df.dropna(
                                subset=["Cost Per Conversion"]
                            ).sort_values(
                                by="Cost Per Conversion"
                            ).head(5)

                            worst = df.dropna(
                                subset=["Cost Per Conversion"]
                            ).sort_values(
                                by="Cost Per Conversion",
                                ascending=False
                            ).head(5)

                            campaign_columns = [
                                "campaign_id",
                                "channel",
                                "spend",
                                "conversions",
                                "CTR (%)",
                                "Conversion Rate (%)",
                                "CPC",
                                "Cost Per Conversion"
                            ]

                            campaign_info = (
                                "BEST CAMPAIGNS:\n"
                               + best[campaign_columns].to_string(index=False, na_rep="N/A")
                                + "\n\nWORST CAMPAIGNS:\n"
                                + worst[campaign_columns].to_string(index=False, na_rep="N/A")
                            )

                            # Calculate channel results using Pandas
                            channel_data = df.groupby("channel").agg({
                                "spend": "sum",
                                "impressions": "sum",
                                "clicks": "sum",
                                "conversions": "sum"
                            }).reset_index()

                            channel_data["CTR (%)"] = (
                                channel_data["clicks"] /
                                channel_data["impressions"].replace(
                                    0, float("nan")
                                ) * 100
                            ).round(2)

                            channel_data["Conversion Rate (%)"] = (
                                channel_data["conversions"] /
                                channel_data["clicks"].replace(
                                    0, float("nan")
                                ) * 100
                            ).round(2)

                            channel_data["Cost Per Conversion"] = (
                                channel_data["spend"] /
                                channel_data["conversions"].replace(
                                    0, float("nan")
                                )
                            ).round(2)

                            channel_info = channel_data.to_string(index=False, na_rep="N/A")                          
                              # AI prompt
                            prompt = f"""
You are a marketing campaign analyst.

Use ONLY the Pandas-calculated results below.
Do not calculate or change any KPI values.

CAMPAIGN RESULTS:
{campaign_info}

CHANNEL RESULTS:
{channel_info}

Prepare the report using these exact headings:

## EXECUTIVE SUMMARY
Write a summary in maximum 200 words.
Identify the best and worst campaigns.

## BUDGET RECOMMENDATIONS
Suggest possible budget shifts between channels.
Explain the reasons. Do not guarantee results.
Present budget recommendations as clear, easy-to-understand bullet points.

## FIVE-SLIDE REVIEW MEETING OUTLINE
Give exactly five slide titles with short points.

Treat all recommendations as suggestions, not guarantees.
"""

                            # Get AI response
                            with st.spinner("Generating your AI report..."):

                                response = client.chat.completions.create(
                                    model="openai/gpt-oss-120b",
                                    messages=[
                                        {
                                            "role": "user",
                                            "content": prompt
                                        }
                                    ],
                                    max_completion_tokens=1500
                                )

                            report = response.choices[0].message.content

                            if report:

                                st.markdown(report)

                    
                               # Extract slide outline
                                import re

                                clean_report = report.replace("‑", "-").replace("–", "-").replace("—", "-")

                                match = re.search(
                                    r"FIVE-SLIDE\s+REVIEW\s+MEETING\s+OUTLINE",
                                    clean_report,
                                    re.IGNORECASE
                                )

                                if match:
                                    slide_outline = clean_report[match.start():]
                                else:
                                    slide_outline = "Five-slide outline was not found in the AI report."
                                # Download full report
                                st.download_button(
                                    label="📥 Download Full AI Report",
                                    data=report,
                                    file_name="marketing_campaign_report.md",
                                    mime="text/markdown"
                                )

                                # Download slide outline
                                st.download_button(
                                    label="📥 Download 5-Slide Outline",
                                    data=slide_outline,
                                    file_name="five_slide_review_outline.md",
                                    mime="text/markdown"
                                )

                            else:
                                st.warning("AI returned an empty report.")

                        except Exception as e:
                            st.error(f"Groq AI error: {e}")

    except Exception as e:
        st.error(f"Unable to read this CSV file: {e}")

else:
    st.info("Please upload a CSV file to begin.")
