# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# import os
# from read_requirements import read_requirements
# from langchain_core.prompts import PromptTemplate
# from pydantic import BaseModel, Field
# from excel_handler import load_excel_template,add_test_cases



# load_dotenv()


# class TestCase(BaseModel):
#     test_case_id: str = Field(description="Unique test case ID")
#     title: str = Field(description="Test case title")
#     description: str = Field(description="What the test case verifies")
#     preconditions: str = Field(description="Conditions required before testing")
#     test_steps: list[str] = Field(description="Steps to execute the test")
#     expected_result: str = Field(description="Expected outcome")
#     priority: str = Field(description="Test case priority")

# class TestCases(BaseModel):
#     test_cases: list[TestCase]


# llm = ChatGroq(
#     model="openai/gpt-oss-20b",
#     temperature=0.5,
#     api_key=os.getenv("GROQ_API_KEY")
# )



# text = read_requirements("data/requirements.pdf")


# prompt = PromptTemplate(
#   input_variables=['text'],
#   template="""
# You are a professional QA tester.

#     Generate test cases based on these requirements:

#     {text}

#     Generate relevant software test cases based on these requirements.
#     Include positive and negative test scenarios.
#     Rules:
# 1. Do not invent features or functionalities.
# 2. Do not assume requirements that are not mentioned.
# 3. Include positive and negative test scenarios.
# 4. Cover every requirement.
# 5. Keep test cases relevant to the provided requirements.
# 6. Do not add unrelated security or session management scenarios.
# """
# )

# structured_llm= llm.with_structured_output(TestCases)
# chain = prompt|structured_llm

# response = chain.invoke({
#   'text':text
# })

# workbook, sheet, header = load_excel_template(
#     "data/test_case_template.xlsx"
# )

# add_test_cases(sheet, response.test_cases)

# workbook.save("output/generated_test_cases.xlsx")















from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

from read_requirements import read_requirements
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from excel_handler import load_excel_template, add_test_cases


load_dotenv()


# Structure of one test case
class TestCase(BaseModel):
    test_case_id: str = Field(description="Unique test case ID")
    title: str = Field(description="Test case title")
    description: str = Field(description="What the test case verifies")
    preconditions: str = Field(description="Conditions required before testing")
    test_steps: list[str] = Field(description="Steps to execute the test")
    expected_result: str = Field(description="Expected outcome")
    priority: str = Field(description="Test case priority")


# Structure containing multiple test cases
class TestCases(BaseModel):
    test_cases: list[TestCase]


# Main backend function
def generate_test_cases(pdf_path, excel_path, output_path):

    # 1. Read PDF requirements
    text = read_requirements(pdf_path)

    # 2. Connect Groq LLM
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.5,
        api_key=os.getenv("GROQ_API_KEY")
    )

    # 3. Create prompt
    prompt = PromptTemplate(
        input_variables=["text"],
        template="""
You are a professional QA tester.

Generate test cases based on these requirements:

{text}

Generate relevant software test cases based on these requirements.
Include positive and negative test scenarios.

Rules:
1. Do not invent features or functionalities.
2. Do not assume requirements that are not mentioned.
3. Include positive and negative test scenarios.
4. Cover every requirement.
5. Keep test cases relevant to the provided requirements.
6. Do not add unrelated security or session management scenarios.
"""
    )

    # 4. Generate structured test cases
    structured_llm = llm.with_structured_output(TestCases)

    chain = prompt | structured_llm

    response = chain.invoke({
        "text": text
    })

    # 5. Open Excel template
    workbook, sheet, header = load_excel_template(excel_path)

    # 6. Add generated test cases
    add_test_cases(sheet, response.test_cases)

    # 7. Save completed Excel file
    workbook.save(output_path)

    return output_path