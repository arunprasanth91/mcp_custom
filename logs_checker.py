import os
from fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("LocalLogAnalyzer")

# Define a safe local directory for logs
LOG_DIR = "./logs"

# Ensure the log directory exists and has a sample file for testing
os.makedirs(LOG_DIR, exist_ok=True)
sample_log_path = os.path.join(LOG_DIR, "app.log")
if not os.path.exists(sample_log_path):
    with open(sample_log_path, "w") as f:
        f.write(
            "[INFO] Server started\n[WARNING] High memory usage\n[ERROR] Database connection failed: Timeout after 30s\n")


# ==========================================
# 1. THE TOOL (Local Filesystem Reader)
# ==========================================
@mcp.tool()
def read_local_logs(filename: str, line_count: int = 20) -> str:
    """
    Reads the tail end of a specific log file from the local logs directory.
    """
    # Securely resolve file path to prevent directory traversal attacks
    safe_path = os.path.abspath(os.path.join(LOG_DIR, filename))
    if not safe_path.startswith(os.path.abspath(LOG_DIR)):
        return "Error: Unauthorized file access attempt."

    if not os.path.exists(safe_path):
        return f"Error: Log file '{filename}' not found."

    try:
        with open(safe_path, "r", encoding="utf-8") as file:
            lines = file.readlines()
            # Grab only the last N lines
            tail_lines = lines[-line_count:]
            return "".join(tail_lines)
    except Exception as e:
        return f"Error reading logs: {str(e)}"


# ==========================================
# 2. THE PROMPT (The Debugging Playbook)
# ==========================================
@mcp.prompt()
def troubleshoot_error(filename: str) -> str:
    """
    Sets up a system diagnostic playbook by fetching recent local logs.
    """
    # Pre-fetch the latest 50 lines of logs directly inside the prompt
    recent_logs = read_local_logs(filename=filename, line_count=50)

    return (
        f"You are a Senior Site Reliability Engineer (SRE) investigating an incident.\n"
        f"Analyze the following recent log entries from '{filename}' to pinpoint the root cause:\n\n"
        f"```text\n"
        f"{recent_logs}\n"
        f"```\n\n"
        f"Please provide your diagnosis in this format:\n"
        f"1. **Root Cause Analysis**: What broke and why?\n"
        f"2. **Impact Assessment**: How severe is this for the system?\n"
        f"3. **Remediation Steps**: Exact commands or fixes needed to resolve this immediately."
    )


if __name__ == "__main__":
    mcp.run()
