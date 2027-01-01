import streamlit as st
from dotenv import load_dotenv

from meeting_minutes.config import ConfigurationError, load_settings
from meeting_minutes.cost import estimate_cost
from meeting_minutes.service import (
    InputError,
    MinutesServiceError,
    generate_minutes,
)

load_dotenv()

st.set_page_config(
    page_title="Meeting Minutes Generator",
    page_icon="📝",
    layout="wide",
)

st.title("📝 Meeting Minutes Generator")
st.caption("Turn raw meeting notes into structured, professional minutes using Gemini.")

# Load configuration
try:
    settings = load_settings()
except ConfigurationError as exc:
    st.error(str(exc))
    st.info("Check your .env file and ensure your Gemini API key is configured.")
    st.stop()

# Input section
st.subheader("Meeting Notes")

notes = st.text_area(
    "Paste your meeting notes or transcript below:",
    height=250,
    placeholder="Example:\nTeam meeting held on...\nDiscussed project progress...\nJohn will complete the report...",
)

if st.button("Generate Meeting Minutes", type="primary"):
    try:
        with st.spinner("Generating your meeting minutes..."):
            result = generate_minutes(notes, settings)

        st.session_state["minutes"] = result.minutes
        st.session_state["usage"] = result.usage

        st.success("Meeting minutes generated successfully!")

    except InputError as exc:
        st.warning(str(exc))

    except MinutesServiceError as exc:
        st.error(str(exc))

# Results section
if "minutes" in st.session_state:
    st.divider()
    st.subheader("Generated Meeting Minutes")

    minutes = st.session_state["minutes"]
    usage = st.session_state["usage"]

    st.markdown(minutes)

    st.download_button(
        label="Download Meeting Minutes",
        data=minutes,
        file_name="meeting_minutes.md",
        mime="text/markdown",
    )

    st.divider()
    st.subheader("API Usage")

    col1, col2, col3 = st.columns(3)

    col1.metric("Input Tokens", usage.input_tokens)
    col2.metric("Output Tokens", usage.output_tokens)
    col3.metric("Total Tokens", usage.total_tokens)

    estimated_cost = estimate_cost(
        usage.input_tokens,
        usage.output_tokens,
        settings.input_cost_per_million,
        settings.output_cost_per_million,
    )

    if estimated_cost is not None:
        st.metric("Estimated API Cost (USD)", f"${estimated_cost:.6f}")
    else:
        st.caption("Add Gemini token pricing to your .env file to calculate estimated costs.")