import streamlit as st
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime, date

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Centralized Recruitment System",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Recruitment Tracking System")
st.caption("Centralized Recruitment Database")

# =========================================================
# GOOGLE SHEETS CONNECTION
# =========================================================

scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_info(
    st.secrets["gcp_service_account"],
    scopes=[
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]
)

client = gspread.authorize(creds)

spreadsheet = client.open_by_key(
    "1q_PGc35Ya8KHKsGhcjRfkf4SJ9iDjVSyBPpoN8VW7YU"
)
worksheet = spreadsheet.worksheet(
    "rec_progress"
)

# =========================================================
# LOAD DATA
# =========================================================

data = worksheet.get_all_records()

df = pd.DataFrame(data)

# =========================================================
# MODE
# =========================================================

mode = st.radio(
    "Select Mode",
    ["New Candidate", "Edit Candidate"],
    horizontal=True
)

# =========================================================
# SEARCH EDIT MODE
# =========================================================

selected_data = None
selected_index = None

if mode == "Edit Candidate":

    st.subheader("🔍 Search Candidate")

    search_candidate = st.text_input(
        "Search Candidate Name"
    )

    if search_candidate:

        filtered_df = df[
            df["candidate_name"]
            .astype(str)
            .str.contains(
                search_candidate,
                case=False,
                na=False
            )
        ]

        if not filtered_df.empty:

            selected_option = st.selectbox(
                "Select Candidate",
                filtered_df.apply(
                    lambda x:
                    f"{x['candidate_name']} | {x['position_id']}",
                    axis=1
                )
            )

            selected_data = filtered_df[
                filtered_df.apply(
                    lambda x:
                    f"{x['candidate_name']} | {x['position_id']}",
                    axis=1
                ) == selected_option
            ].iloc[0]

            selected_index = filtered_df[
                filtered_df.apply(
                    lambda x:
                    f"{x['candidate_name']} | {x['position_id']}",
                    axis=1
                ) == selected_option
            ].index[0]

# =========================================================
# DEFAULT VALUE FUNCTION
# =========================================================

def get_value(column_name):

    if selected_data is not None:

        return selected_data.get(column_name, "")

    return ""

# =========================================================
# FORM
# =========================================================

with st.form("recruitment_form"):

    # =====================================================
    # HEADER
    # =====================================================

    st.markdown("## 👤 Candidate Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        candidate_name = st.text_input(
            "Candidate Name",
            value=get_value("candidate_name")
        )

    with col2:
        position_id = st.text_input(
            "Position ID",
            value=get_value("position_id")
        )

    with col3:
        source_cv = st.selectbox(
            "Source CV",
            [
                "LinkedIn",
                "Jobstreet",
                "Referral",
                "Instagram",
                "Other"
            ]
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        loc_alternate = st.text_input(
            "Location Alternate",
            value=get_value("loc_alternate")
        )

    with col2:
        screening_by = st.text_input(
            "Screening By",
            value=get_value("screening_by")
        )

    with col3:
        interview_hr_by = st.text_input(
            "Interview HR By",
            value=get_value("interview_hr_by")
        )

    # =====================================================
    # STAGE 1
    # =====================================================

    with st.expander(
        "📌 Stage 1 — Routing PRF",
        expanded=True
    ):

        col1, col2, col3 = st.columns(3)

        with col1:
            start_prf_routing = st.date_input(
                "Start Routing PRF",
                value=date.today()
            )

        with col2:
            complete_prf_routing = st.date_input(
                "Complete Routing PRF",
                value=date.today()
            )

        with col3:

            sla1 = (
                complete_prf_routing -
                start_prf_routing
            ).days

            st.metric(
                "SLA Routing",
                f"{sla1} Days"
            )

        reason_late1 = st.text_area(
            "Reason Late",
            value=get_value("reason_late1")
        )

    # =====================================================
    # STAGE 2
    # =====================================================

    with st.expander(
        "📌 Stage 2 — Screening CV"
    ):

        col1, col2, col3 = st.columns(3)

        with col1:
            pic_screening = st.text_input(
                "PIC Screening CV",
                value=get_value("pic_screening")
            )

        with col2:
            start_screening_cv = st.date_input(
                "Start Screening CV",
                value=date.today()
            )

        with col3:
            complete_screening_cv = st.date_input(
                "Complete Screening CV",
                value=date.today()
            )

        sla2 = (
            complete_screening_cv -
            start_screening_cv
        ).days

        st.metric(
            "SLA Screening",
            f"{sla2} Days"
        )

        reason_late2 = st.text_area(
            "Reason Late Screening",
            value=get_value("reason_late2")
        )

        result_screening_cv = st.selectbox(
            "Result Screening CV",
            [
                "PROCESS",
                "PASS",
                "FAIL"
            ]
        )

    # =====================================================
    # STAGE 3
    # =====================================================

    with st.expander(
        "📌 Stage 3 — Interview HR"
    ):

        col1, col2, col3 = st.columns(3)

        with col1:
            start_interview_hr = st.date_input(
                "Start Interview HR",
                value=date.today()
            )

        with col2:
            complete_interview_hr = st.date_input(
                "Complete Interview HR",
                value=date.today()
            )

        with col3:

            sla3 = (
                complete_interview_hr -
                start_interview_hr
            ).days

            st.metric(
                "SLA Interview HR",
                f"{sla3} Days"
            )

        reason_late3 = st.text_area(
            "Reason Late Interview HR",
            value=get_value("reason_late3")
        )

        result_interview_hr = st.selectbox(
            "Result Interview HR",
            [
                "PROCESS",
                "PASS",
                "FAIL"
            ]
        )

    # =====================================================
    # STAGE 4
    # =====================================================

    with st.expander(
        "📌 Stage 4 — Interview User"
    ):

        col1, col2, col3 = st.columns(3)

        with col1:
            interview_user_by = st.text_input(
                "Interview User By",
                value=get_value("interview_user_by")
            )

        with col2:
            start_interview_user = st.date_input(
                "Start Interview User",
                value=date.today()
            )

        with col3:
            complete_interview_user = st.date_input(
                "Complete Interview User",
                value=date.today()
            )

        sla4 = (
            complete_interview_user -
            start_interview_user
        ).days

        st.metric(
            "SLA Interview User",
            f"{sla4} Days"
        )

        reason_late4 = st.text_area(
            "Reason Late Interview User",
            value=get_value("reason_late4")
        )

        result_interview_user = st.selectbox(
            "Result Interview User",
            [
                "PROCESS",
                "PASS",
                "FAIL"
            ]
        )

    # =====================================================
    # STAGE 5
    # =====================================================

    with st.expander(
        "📌 Stage 5 — Psychotest"
    ):

        col1, col2, col3 = st.columns(3)

        with col1:
            psychotest_by = st.text_input(
                "Psychotest By",
                value=get_value("psychotest_by")
            )

        with col2:
            start_psychotest = st.date_input(
                "Start Psychotest",
                value=date.today()
            )

        with col3:
            complete_psychotest = st.date_input(
                "Complete Psychotest",
                value=date.today()
            )

        sla5 = (
            complete_psychotest -
            start_psychotest
        ).days

        st.metric(
            "SLA Psychotest",
            f"{sla5} Days"
        )

        reason_late5 = st.text_area(
            "Reason Late Psychotest",
            value=get_value("reason_late5")
        )

        result_psychotest = st.selectbox(
            "Result Psychotest",
            [
                "PROCESS",
                "PASS",
                "FAIL"
            ]
        )

    # =====================================================
    # STAGE 6
    # =====================================================

    with st.expander(
        "📌 Stage 6 — Offering"
    ):

        col1, col2 = st.columns(2)

        with col1:
            start_offering = st.date_input(
                "Start Offering",
                value=date.today()
            )

        with col2:
            complete_offering = st.date_input(
                "Complete Offering",
                value=date.today()
            )

        sla6 = (
            complete_offering -
            start_offering
        ).days

        st.metric(
            "SLA Offering",
            f"{sla6} Days"
        )

        reason_late6 = st.text_area(
            "Reason Late Offering",
            value=get_value("reason_late6")
        )

        result_offering = st.selectbox(
            "Result Offering",
            [
                "PROCESS",
                "ACCEPT",
                "REJECT"
            ]
        )

    # =====================================================
    # STAGE 7
    # =====================================================

    with st.expander(
        "📌 Stage 7 — MCU"
    ):

        col1, col2, col3 = st.columns(3)

        with col1:
            mcu_by = st.text_input(
                "MCU By",
                value=get_value("mcu_by")
            )

        with col2:
            mcu_loc = st.text_input(
                "MCU Location",
                value=get_value("mcu_loc")
            )

        with col3:
            mcu_date = st.date_input(
                "MCU Date",
                value=date.today()
            )

        result_mcu = st.selectbox(
            "MCU Result",
            [
                "PROCESS",
                "FIT",
                "NOT FIT"
            ]
        )

    # =====================================================
    # SUBMIT
    # =====================================================

    submit_button = st.form_submit_button(
        "💾 Save Data"
    )

# =========================================================
# SAVE PROCESS
# =========================================================

if submit_button:

    if mode == "New Candidate":

        candidate_id = f"CND-{len(df)+1:05}"

        worksheet.append_row([

            candidate_id,
            candidate_name,
            position_id,
            source_cv,
            loc_alternate,

            screening_by,
            interview_hr_by,

            str(start_prf_routing),
            str(complete_prf_routing),
            sla1,
            reason_late1,

            pic_screening,
            str(start_screening_cv),
            str(complete_screening_cv),
            sla2,
            reason_late2,
            result_screening_cv,

            str(start_interview_hr),
            str(complete_interview_hr),
            sla3,
            reason_late3,
            result_interview_hr

        ])

        st.success(
            f"{candidate_name} berhasil ditambahkan"
        )

        st.balloons()

    elif mode == "Edit Candidate":

        actual_row = selected_index + 2

        worksheet.update(
            f"B{actual_row}",
            candidate_name
        )

        worksheet.update(
            f"C{actual_row}",
            position_id
        )

        worksheet.update(
            f"D{actual_row}",
            source_cv
        )

        worksheet.update(
            f"E{actual_row}",
            loc_alternate
        )

        worksheet.update(
            f"K{actual_row}",
            reason_late1
        )

        worksheet.update(
            f"Q{actual_row}",
            result_screening_cv
        )

        worksheet.update(
            f"W{actual_row}",
            result_interview_hr
        )

        st.success(
            "Data berhasil diupdate"
        )

        st.rerun()
