from typing import Any

from mcp.server.fastmcp import FastMCP
import pandas as pd
import openpyxl, xlrd, json


mcp = FastMCP("reader")
file_path = "C:\\Programming\\MCP_PROJECTS\\ON_MY_OWN_MCP\\Beta_Programs\\Book1.xlsx"

#Direct Execution function
#Reads the excel and returns the data in json format
@mcp.tool()
def read_excel(resource_name: str) -> Any:
    # Read the Excel file
    df = pd.read_excel(file_path)  # requires openpyxl for .xlsx
    
    # Ensure column names are consistent
    # Example: Resource_name, resource_Id, resource_shift_preferences
    
    # Filter by resource name
    result = df.loc[df['Resource_Name'] == resource_name, 'resource_shift_preferences']
    
    if not result.empty:
        return result.values[0] # return the preference
    else:
        return f"No shift preference found for {resource_name}"
    
#Executable function


#Initialize the MCP server
def main():
    # Initialize and run the server
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
