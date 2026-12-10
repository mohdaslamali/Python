# Session 4 – Tool Calling & Model Context Protocol (MCP)

## Overview
This session focuses on understanding how Large Language Models (LLMs) interact with external tools using Tool Calling and the Model Context Protocol (MCP).
The practical exercise demonstrates how an AI assistant discovers available tools, requests tool execution, and follows host-side authorization policies.

## Concepts Covered
- Tool Calling in LLMs
- Model Context Protocol (MCP)
- MCP Server and Client
- Tool Discovery
- Tool Execution
- Host-side Authorization
- Read-only Tool Access
- Error Handling and Validation

## Practical Exercises
1. Created an MCP server named **AcmeCloud**.
2. Registered tools for checking refund status, checking account status, and unlocking accounts.
3. Connected the assistant to the MCP server.
4. Tested tool discovery and execution.
5. Compared tool discovery with execution authorization.
6. Tested read-only access restrictions.
7. Checked account and refund details using sample customer IDs.

## Tools Used
- Python
- Jupyter Notebook / Google Colab / Kaggle
- Model Context Protocol (MCP)
- LLM Tool Calling

## Test Results

| Test Case | Expected Result |
| :--- | :--- |
| Check account C102 | Account status: Locked |
| Check account C101 | Account status: Active |
| Check unknown customer | Account not found |
| Unlock account C102 | Denied by host authorization |
| Check unknown refund R999 | Refund not found |

## Key Learning
Tool discovery does not automatically authorize tool execution. The host application must verify whether a requested operation is permitted before allowing the tool to run.

## File
- `session_4_tool_calling_model_context_protocol.ipynb`: This notebook contains the practical implementation, test cases, and outputs.
