from langchain_community.document_loaders import PyPDFLoader


def read_requirements(path):

    loader = PyPDFLoader(path)

    documents = loader.load()

    requirement_text = ""

    for doc in documents:
        requirement_text += doc.page_content + "\n"

    return requirement_text