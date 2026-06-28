import os
from src.tools.file_ops import save_report_to_disk
from src.tools.search import competitor_web_search

def test_save_report_to_disk_success():
    """
    Verifies that the file operations module can write data to disk smoothly 
    and validates that clean logs/confirmations are delivered.
    """
    test_filename = "local_storage/test_report_matrix.txt"
    test_data = "This is an automated production test payload stream."

    # Execute the file operation tool
    result = save_report_to_disk(data=test_data, filename=test_filename)

    # Assertions to ensure standard operational excellence
    assert os.path.exists(test_filename) is True
    assert "Process completed successfully" in result

    # Clean up the generated file cluster after verifying assertion integrity
    if os.path.exists(test_filename):
        os.remove(test_filename)


def test_competitor_web_search_functional():
    """
    Executes a baseline query through the web search tool architecture 
    to verify that network wrappers or error catch blocks respond dynamically.
    """
    query = "Test Query 2026 Verification"
    
    # Execute the tool
    result = competitor_web_search(query=query)
    
    # Assert that the tool returns a string layout (either data or graceful 'No results' flag)
    assert isinstance(result, str)
    assert len(result) > 0