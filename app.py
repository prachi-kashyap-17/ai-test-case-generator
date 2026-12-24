import streamlit as st
from llm import generate_test_cases
import tempfile #tempory file bana na ka liya 
import os
import openpyxl



st.set_page_config(
    page_title="AI Test Case Generator",
    page_icon="🧪"
)



st.title("AI Test Case Generator")

st.write(
    "Generate software test cases automatically "
    "using AI and your requirements document."
)

st.subheader("Upload Requirements")

pdf_file = st.file_uploader(
    "Upload Requirements PDF",
    type=["pdf"]
)


excel_file = st.file_uploader(
    "Upload Excel Template",
    type=["xlsx"]
)

if pdf_file and excel_file:
    if st.button("Generate Test Cases"):
        st.session_state.generated = False
        with tempfile.NamedTemporaryFile(delete=False,suffix=".pdf") as temp_pdf:
            temp_pdf.write(pdf_file.getvalue())
            pdf_path=temp_pdf.name

        with tempfile.NamedTemporaryFile(delete=False,suffix=".xlsx") as temp_excel:
            temp_excel.write(excel_file.getvalue())
            excel_path = temp_excel.name

        output_path = "output/generated_test_cases.xlsx"

        try:
            with st.spinner("AI is generating test cases..."):
                generate_test_cases(pdf_path, excel_path, output_path)

            st.success("Test cases generated successfully!")

            workbook = openpyxl.load_workbook(output_path)
            sheet = workbook.active
            total_case=sheet.max_row-1
            priorities = {
                    "High": 0,
                    "Medium": 0,
                    "Low": 0
                }
            for row in sheet.iter_rows(min_row=2,values_only=True):
                priority=row[6]
                if priority in  priorities:
                    priorities[priority]+=1

            st.subheader("Test case summary dashboard")
            col1,col2,col3,col4 = st.columns(4)
            col1.metric("Total Test Cases", total_case)
            col2.metric("High Priority", priorities["High"])
            col3.metric("Medium Priority", priorities["Medium"])
            col4.metric("Low Priority", priorities["Low"])

            st.subheader("Priority Distribution")

            st.bar_chart(priorities)

            with open(output_path, "rb") as file:
                st.download_button(
                    label="Download Generated Test Cases",
                    data=file,
                    file_name="generated_test_cases.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

        except Exception as e:
            st.error(str(e))