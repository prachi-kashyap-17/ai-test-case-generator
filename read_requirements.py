from langchain_community.document_loaders import PyPDFLoader


def read_requirements(path,llm):

    loader = PyPDFLoader(path)

    documents = loader.load()

    requirement_text = ""

    for doc in documents:
        requirement_text += doc.page_content + "\n"

    # Check 1: PDF empty toh nahi hai
    if not requirement_text.strip():
        raise ValueError("PDF is empty or contains no readable text!")

    # Check 2: PDF mein sufficient content hai ya nahi
    if len(requirement_text.strip()) < 30:
        raise ValueError("Invalid PDF! Please upload a valid requirements document.")

     # 3. Validate PDF using Groq
    prompt = f"""
You are a software requirements document validator.

Check whether this document contains software
requirements, user stories, or application features.

Return only VALID or INVALID.

INVALID examples:
- Recipe
- Story
- Resume
- Holiday notice
- Newspaper
- Unrelated documents

Document:
{requirement_text[:6000]}
"""

    response = llm.invoke(prompt)

    result = response.content.strip().upper()

    if result != "VALID":
        raise ValueError(
            "Invalid PDF! Please upload a software requirements document."
        )

    return requirement_text