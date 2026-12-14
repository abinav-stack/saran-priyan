
import streamlit as st
import pandas as pd
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="Crop Yield Advisory Assistant",
    page_icon="🌾",
    layout="wide"
)
try:
    groq_api_key = st.secrets["GROQ_API_KEY"]
    client = Groq(api_key=groq_api_key)
except Exception:
    st.error("Groq API key not found. Please check your secrets.toml file.")
    st.stop()

# Project title
st.title("🌾 Crop Yield Advisory Assistant")

st.write(
    "An AI-powered assistant that helps agriculture officers "
    "analyze crop yields and provide farming advice."
)

st.divider()

# CSV file upload
st.header("📁 Upload Farm Dataset")

uploaded_file = st.file_uploader(
    "Upload your crop_yield.csv file",
    type=["csv"]
)

# Required columns
required_columns = [
    "farm_id",
    "district",
    "crop",
    "season",
    "rainfall_mm",
    "fertilizer_kg",
    "yield_qtl"
]

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("The uploaded CSV file is empty.")

        elif not all(col in df.columns for col in required_columns):
            st.error("The CSV file is missing required columns.")

        else:
            st.success("Dataset uploaded successfully!")

            st.subheader("Dataset Preview")
            st.dataframe(df, use_container_width=True)

            st.write("Total Farms:", len(df))

            st.divider()
            st.header("📊 Crop-wise Average Yield")

            crop_average = df.groupby("crop")["yield_qtl"].mean().reset_index()

            crop_average.columns = ["Crop", "Average Yield (quintals)"]

            st.dataframe(crop_average, use_container_width=True)
            st.divider()
            st.header("🏘️ District-wise Average Yield")

            district_average = df.groupby("district")["yield_qtl"].mean().reset_index()

            district_average.columns = ["District", "Average Yield (quintals)"]

            st.dataframe(district_average, use_container_width=True)
            st.divider()
            st.header("⚠️ Low-Yield Farms")

            district_avg = df.groupby("district")["yield_qtl"].transform("mean")

            df["district_average"] = district_avg

            low_yield_farms = df[df["yield_qtl"] < (df["district_average"] * 0.80)]

            st.write("Number of Low-Yield Farms:", len(low_yield_farms))

            st.dataframe(low_yield_farms, use_container_width=True)


            st.divider()
            st.header("📈 District Yield Comparison")

            chart_data = df.groupby("district")["yield_qtl"].mean()

            st.bar_chart(chart_data)
            st.divider()
            st.header("🤖 AI Farming Advisory")

            if not low_yield_farms.empty:
                selected_farm = st.selectbox(
                    "Select a low-yield farm",
                    low_yield_farms["farm_id"].astype(str).tolist()
                )

                farm_data = low_yield_farms[
                    low_yield_farms["farm_id"].astype(str) == selected_farm
                ].iloc[0]

                st.write("Selected Farm Details:")
                st.dataframe(farm_data.to_frame().T, use_container_width=True)
                selected_language = st.selectbox(
                    "Choose advisory language",
                    ["Tamil", "Hindi"]
                )
                if st.button("Generate AI Advisory"):
                    with st.spinner("AI is analyzing the farm data..."):
                        try:
                            prompt = f"""
                            You are an agricultural advisory assistant.

                            Analyze this farm information:
                            Farm ID: {farm_data['farm_id']}
                            District: {farm_data['district']}
                            Crop: {farm_data['crop']}
                            Season: {farm_data['season']}
                            Rainfall: {farm_data['rainfall_mm']} mm
                            Fertilizer: {farm_data['fertilizer_kg']} kg
                            Yield: {farm_data['yield_qtl']} quintals
                            District Average Yield: {farm_data['district_average']} quintals

                            Give a simple farming advisory based only on this data.
                            Use cautious language such as "the data suggests".
                            Do not claim definite causes.
                            Do not recommend pesticides or chemical doses.
                            Also provide questions an agriculture officer should ask the farmer.
                            Also provide the advisory in English.
                            Translate the same advisory into {selected_language}.
                            Keep all crop names scientifically and contextually correct.
                            For example, Paddy means धान in Hindi and நெல் in Tamil, never Papaya.
                            Do not change the crop type mentioned in the farm data.
                            Do not assume fertilizer or rainfall is insufficient without supporting evidence.
                            Keep the meaning identical in both languages.
                            Provide questions an agriculture officer should ask the farmer in both languages.
                             Format your response using these exact headings:

                            ENGLISH ADVISORY:
                            Write the English farming advisory here.

                            TAMIL ADVISORY:
                            Write the Tamil farming advisory here.

                            HINDI ADVISORY:
                            Write the Hindi farming advisory here.

                            QUESTIONS FOR FARMER:
                            List questions in English.

                            QUESTIONS IN SELECTED LANGUAGE:
                            Translate those questions into {selected_language}.


                            """

                            response = client.chat.completions.create(
                                model="openai/gpt-oss-20b",
                                messages=[
                                    {"role": "user", "content": prompt}
                                ],
                                temperature=0.3,
                                max_tokens=2500
                            )

                            advisory = response.choices[0].message.content
                            
                            english_advisory = advisory.split("TAMIL ADVISORY:")[0]
                            english_advisory = english_advisory.replace("ENGLISH ADVISORY:", "").strip()

                            tamil_advisory = advisory.split("TAMIL ADVISORY:")[1].split("HINDI ADVISORY:")[0].strip()

                            hindi_advisory = advisory.split("HINDI ADVISORY:")[1].split("QUESTIONS FOR FARMER:")[0].strip()

                            farmer_questions = advisory.split("QUESTIONS FOR FARMER:")[1].split("QUESTIONS IN SELECTED LANGUAGE:")[0].strip()

                            translated_questions = advisory.split("QUESTIONS IN SELECTED LANGUAGE:")[1].strip()
    

                            st.subheader("🌱 AI Farming Advisory")
                            

                            st.subheader("🇬🇧 English Farming Advisory")
                            st.write(english_advisory)

                            st.subheader(f"🌐 {selected_language} Advisory")

                            if selected_language == "Tamil":
                                st.write(tamil_advisory)
                            else:
                                st.write(hindi_advisory)

                            st.subheader("❓ Questions to Ask the Farmer")
                            st.write(farmer_questions)

                            st.subheader("🌐 Questions in Selected Language")

                            st.write(translated_questions)
                        except Exception as e:
                            st.error(f"Groq AI Error: {e}")

            else:
                st.info("No low-yield farms found in this dataset.")

    except pd.errors.EmptyDataError:
        st.error("The uploaded CSV file is empty.")

    except Exception as e:
        st.error(f"Error reading CSV file: {e}")

else:
    st.info("Please upload your crop_yield.csv file to continue.")

    
           
