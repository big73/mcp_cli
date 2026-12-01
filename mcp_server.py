from pydantic import Field
from mcp.server.fastmcp import FastMCP

# Create a new MCP server
mcp = FastMCP("DocumentMCP", log_level="ERROR")

# document's name: document's content dictionary
docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

##########################
#           TOOLS
##########################

@mcp.tool(
    name="read_doc",
    description="Read the content of a document",
)
def read_doc(
    doc_id: str = Field(..., description="The id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")
    
    return docs[doc_id]
    
@mcp.tool(
    name="edit_doc",
    description="Edit the content of a document",
)
def edit_doc(
    doc_id: str = Field(..., description="The id of the document to edit"),
    old_content: str = Field(..., description="The old text to replace"),
    new_content: str = Field(..., description="The new content to insert at the place of the older one")
):
    if doc_id not in docs:
        raise ValueError(f"Document {doc_id} not found")

    docs[doc_id] = docs[doc_id].replace(old_content, new_content)
    return f"Document {doc_id} has been updated"

##########################
#           RESOURCES
##########################

@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())

# TODO: Write a resource to return the contents of a particular doc
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document with id: {doc_id} not found")

    return docs[doc_id]

# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
