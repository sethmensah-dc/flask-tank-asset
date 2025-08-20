import joblib
import pandas as pd
import streamlit as st
from label_mappings import Environment, Material,Material_Family, Material_Group, Condition_Comment, UNS, Localized_Attack
from datetime import datetime, timedelta



def get_code(mapping_dict, value):
    for code, label in mapping_dict.items():
        if label.lower() == value.lower():
            return code
    return None

st.title("🛢️ Tank Corrosion Rate Predictor")

# --------- FIRST FORM: Get user input and predict ----------
with st.form("prediction_form"):
    st.subheader("📋 Enter Tank & Material Info")

    environment = st.text_input("Environment")
    material = st.text_input("Material")
    material_family = st.text_input("Material Family")
    material_group = st.text_input("Material Group")
    condition_comment = st.text_input("Condition / Comment")
    uns = st.text_input("UNS")
    localized_attack = st.text_input("Localized Attack (Yes/No)")

    duration = st.number_input("Duration (days)", min_value=0.0)
    temp_c = st.number_input("Temperature (°C)", format="%.2f")
    temp_f = st.number_input("Temperature (°F)", format="%.2f")

    submitted = st.form_submit_button("Predict Corrosion Rate")

# --------- On submission of first form ----------
if submitted:
    try:
        # Map to codes
        env_code = get_code(Environment, environment)
        mat_code = get_code(Material, material)
        fam_code = get_code(Material_Family, material_family)
        group_code = get_code(Material_Group, material_group)
        cond_code = get_code(Condition_Comment, condition_comment)
        uns_code = get_code(UNS, uns)
        loc_code = get_code(Localized_Attack, localized_attack)

        if None in [env_code, mat_code, fam_code, group_code, cond_code, uns_code, loc_code]:
            st.error("❌ One or more inputs are invalid.")
        else:
            input_data = [[
                env_code, mat_code, fam_code, group_code,
                cond_code, uns_code, loc_code, duration, temp_c, temp_f
            ]]

            model = joblib.load("voting_regressor_model.pkl")
            corrosion_rate = model.predict(input_data)[0]
            st.success(f"🔩 Predicted Corrosion Rate: **{corrosion_rate:.4f} mm/year**")

            # Save corrosion rate to session so it persists
            st.session_state["corrosion_rate"] = corrosion_rate

    except Exception as e:
        st.error(f"Prediction failed: {e}")

# --------- SECOND FORM: Always shown if we have a prediction ---------
if "corrosion_rate" in st.session_state:
    with st.form("inspection_form"):
        st.subheader("📅 Estimate Next Inspection Date")

        min_thickness = st.number_input("Minimum Thickness (mm)", format="%.2f", key="min_thick")
        rem_thickness = st.number_input("Remaining Thickness (mm)", format="%.2f", key="rem_thick")
        last_insp_date = st.date_input("Last Inspection Date", key="last_insp")

        calc = st.form_submit_button("Calculate Next Inspection Date")

    if calc:
        corrosion_rate = st.session_state["corrosion_rate"]
        if rem_thickness <= min_thickness:
            st.warning("⚠️ Remaining thickness must be greater than minimum thickness.")
        elif corrosion_rate <= 0:
            st.warning("⚠️ Corrosion rate is zero or negative — cannot compute inspection date.")
        else:
            years_until_min = (rem_thickness - min_thickness) / corrosion_rate
            next_insp_date = last_insp_date + timedelta(days=int(years_until_min * 365))

            st.info(f"📆 Estimated Next Inspection Date: **{next_insp_date.strftime('%Y-%m-%d')}**")
            st.write(f"⏳ Time until next inspection: **{years_until_min:.2f} years**")
