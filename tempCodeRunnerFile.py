import streamlit as st

from agents import run_full_analysis



st.set_page_config(
    page_title="Agentic AI Code Intelligence",
    page_icon="🤖",
    layout="wide"
)



st.markdown("""
<style>

html, body, [class*="css"] {
    background-color: #0D1117;
    color: white;
    font-family: 'Segoe UI', sans-serif;
}



.main-title {
    font-size: 42px;
    font-weight: 700;
    color: #58A6FF;
    margin-bottom: 5px;
}



.sub-title {
    color: #8B949E;
    font-size: 18px;
    margin-bottom: 30px;
}



.block-container {
    padding-top: 2rem;
}



.stTextArea textarea {
    background-color: #161B22;
    color: #F0F6FC;
    border: 1px solid #30363D;
    border-radius: 12px;
    font-size: 15px;
}



.stSelectbox div[data-baseweb="select"] {
    background-color: #161B22;
    border-radius: 10px;
}



.stButton button {
    background-color: #238636;
    color: white;
    border-radius: 10px;
    height: 3em;
    font-size: 16px;
    font-weight: 600;
    border: none;
    width: 100%;
}



.metric-card {
    background-color: #161B22;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30363D;
}



.agent-box {
    background-color: #161B22;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #30363D;
    margin-bottom: 10px;
}



.code-box {
    background-color: #161B22;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30363D;
}



</style>
""", unsafe_allow_html=True)



st.markdown(
    '<div class="main-title">Agentic AI Code Intelligence Platform</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Enterprise Multi-Agent AI Software Engineering System powered by Groq LLMs</div>',
    unsafe_allow_html=True
)



left_col, right_col = st.columns([3, 1])



with left_col:

    language = st.selectbox(
        "Programming Language",
        [
            "Python",
            "Java",
            "C",
            "C++",
            "JavaScript",
            "TypeScript",
            "Go",
            "SQL"
        ]
    )



    code_input = st.text_area(
        "Source Code",
        height=450,
        placeholder="Paste your source code here..."
    )



    analyze_button = st.button(
        "Run AI Engineering Analysis"
    )



with right_col:

    st.markdown("### Active AI Agents")

    st.markdown("""
<div class="agent-box">
<b>Review Agent</b><br>
Code quality & architecture analysis
</div>
""", unsafe_allow_html=True)



    st.markdown("""
<div class="agent-box">
<b>Optimization Agent</b><br>
Performance & scalability analysis
</div>
""", unsafe_allow_html=True)



    st.markdown("""
<div class="agent-box">
<b>Security Agent</b><br>
Vulnerability & threat detection
</div>
""", unsafe_allow_html=True)



    st.markdown("""
<div class="agent-box">
<b>Debug Agent</b><br>
Runtime & logic issue analysis
</div>
""", unsafe_allow_html=True)



    st.markdown("""
<div class="agent-box">
<b>Correction Agent</b><br>
Production-ready code refactoring
</div>
""", unsafe_allow_html=True)



if analyze_button:

    if not code_input.strip():

        st.warning("Please paste source code.")

    else:

        with st.spinner("Running Autonomous AI Engineering Pipeline..."):

            results = run_full_analysis(
                code_input,
                language
            )



        st.success("Analysis Completed")



        st.divider()



        summary_col, score_col = st.columns([4, 1])



        with summary_col:

            st.markdown("## Executive Summary")

            st.markdown(results["executive_summary"])



        with score_col:

            st.markdown("""
<div class="metric-card">
<h3>Analysis</h3>
<p>Completed</p>
</div>
""", unsafe_allow_html=True)



        st.divider()



        tabs = st.tabs([
            "Review",
            "Optimization",
            "Security",
            "Debug",
            "Corrected Code"
        ])



        with tabs[0]:

            st.markdown(results["review"])



        with tabs[1]:

            st.markdown(results["optimization"])



        with tabs[2]:

            st.markdown(results["security"])



        with tabs[3]:

            st.markdown(results["debug"])



        with tabs[4]:

            st.markdown("## AI Corrected Production-Ready Code")

            st.code(
                results["corrected_code"],
                language=language.lower()
            )



        st.divider()



        st.markdown("## AI System Capabilities")

        capability_col1, capability_col2, capability_col3 = st.columns(3)



        with capability_col1:

            st.info("Language-Aware Analysis")
            st.info("Security Intelligence")
            st.info("Runtime Debugging")



        with capability_col2:

            st.info("Architecture Review")
            st.info("Performance Optimization")
            st.info("Scalability Insights")



        with capability_col3:

            st.info("AI Refactoring")
            st.info("Production Engineering")
            st.info("Autonomous Code Correction")