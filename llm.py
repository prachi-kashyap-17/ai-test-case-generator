from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

from read_requirements import read_requirements
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field ,ConfigDict
from excel_handler import load_excel_template, add_test_cases


load_dotenv()


class TestCase(BaseModel):
    model_config = ConfigDict(extra="forbid")

    test_case_id: str = Field(description="Unique test case ID")
    title: str = Field(description="Test case title")
    description: str = Field(description="What the test case verifies")
    preconditions: str = Field(description="Conditions required before testing")
    test_steps: list[str] = Field(description="Steps to execute the test")
    expected_result: str = Field(description="Expected outcome")
    priority: str = Field(description="Test case priority")


class TestCases(BaseModel):
    model_config = ConfigDict(extra="forbid")

    test_cases: list[TestCase]


# Main backend function

def generate_test_cases(pdf_path, excel_path, output_path):

    # 1. Connect Groq LLM
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.5,
        api_key=os.getenv("GROQ_API_KEY")
    )

    
    # 2. Read PDF requirements
    text = read_requirements(pdf_path,llm)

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
1. Generate test cases only from the provided requirements.
2. Do not invent features, buttons, pages or functionalities.
3. Cover every requirement with relevant test cases.
4. Include positive and negative scenarios wherever applicable.
5. Include edge cases only when relevant to the specified functionality.
6. Do not generate duplicate test cases.
7. Do not assume expected behaviour that is not mentioned.
8. If expected behaviour is unclear, do not invent an answer.
9. Keep test steps clear and easy to execute manually.
10. Every test case must have a clear expected result.
11. Assign priority as High, Medium or Low.
12. Generate a maximum of 12 test cases.
13. Prioritize requirement coverage over unnecessary repetition.
"""
    )

    # 4. Generate structured test cases
    structured_llm = llm.with_structured_output(
    TestCases,
    method="json_schema",
    strict=True
    )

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