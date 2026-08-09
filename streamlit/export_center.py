import streamlit as st
def show_export_center(df):
    st.title("📥 Export Center")
    st.markdown("---")
    csv = df.to_csv(index=False)
    st.download_button("Download Complete Dataset",csv,"coffee_analysis.csv","text/csv")
    st.info("You can also download individual reports from each dashboard page.")