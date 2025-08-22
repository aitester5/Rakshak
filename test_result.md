#====================================================================================================
# START - Testing Protocol - DO NOT EDIT OR REMOVE THIS SECTION
#====================================================================================================

# THIS SECTION CONTAINS CRITICAL TESTING INSTRUCTIONS FOR BOTH AGENTS
# BOTH MAIN_AGENT AND TESTING_AGENT MUST PRESERVE THIS ENTIRE BLOCK

# Communication Protocol:
# If the `testing_agent` is available, main agent should delegate all testing tasks to it.
#
# You have access to a file called `test_result.md`. This file contains the complete testing state
# and history, and is the primary means of communication between main and the testing agent.
#
# Main and testing agents must follow this exact format to maintain testing data. 
# The testing data must be entered in yaml format Below is the data structure:
# 
## user_problem_statement: {problem_statement}
## backend:
##   - task: "Task name"
##     implemented: true
##     working: true  # or false or "NA"
##     file: "file_path.py"
##     stuck_count: 0
##     priority: "high"  # or "medium" or "low"
##     needs_retesting: false
##     status_history:
##         -working: true  # or false or "NA"
##         -agent: "main"  # or "testing" or "user"
##         -comment: "Detailed comment about status"
##
## frontend:
##   - task: "Task name"
##     implemented: true
##     working: true  # or false or "NA"
##     file: "file_path.js"
##     stuck_count: 0
##     priority: "high"  # or "medium" or "low"
##     needs_retesting: false
##     status_history:
##         -working: true  # or false or "NA"
##         -agent: "main"  # or "testing" or "user"
##         -comment: "Detailed comment about status"
##
## metadata:
##   created_by: "main_agent"
##   version: "1.0"
##   test_sequence: 0
##   run_ui: false
##
## test_plan:
##   current_focus:
##     - "Task name 1"
##     - "Task name 2"
##   stuck_tasks:
##     - "Task name with persistent issues"
##   test_all: false
##   test_priority: "high_first"  # or "sequential" or "stuck_first"
##
## agent_communication:
##     -agent: "main"  # or "testing" or "user"
##     -message: "Communication message between agents"

# Protocol Guidelines for Main agent
#
# 1. Update Test Result File Before Testing:
#    - Main agent must always update the `test_result.md` file before calling the testing agent
#    - Add implementation details to the status_history
#    - Set `needs_retesting` to true for tasks that need testing
#    - Update the `test_plan` section to guide testing priorities
#    - Add a message to `agent_communication` explaining what you've done
#
# 2. Incorporate User Feedback:
#    - When a user provides feedback that something is or isn't working, add this information to the relevant task's status_history
#    - Update the working status based on user feedback
#    - If a user reports an issue with a task that was marked as working, increment the stuck_count
#    - Whenever user reports issue in the app, if we have testing agent and task_result.md file so find the appropriate task for that and append in status_history of that task to contain the user concern and problem as well 
#
# 3. Track Stuck Tasks:
#    - Monitor which tasks have high stuck_count values or where you are fixing same issue again and again, analyze that when you read task_result.md
#    - For persistent issues, use websearch tool to find solutions
#    - Pay special attention to tasks in the stuck_tasks list
#    - When you fix an issue with a stuck task, don't reset the stuck_count until the testing agent confirms it's working
#
# 4. Provide Context to Testing Agent:
#    - When calling the testing agent, provide clear instructions about:
#      - Which tasks need testing (reference the test_plan)
#      - Any authentication details or configuration needed
#      - Specific test scenarios to focus on
#      - Any known issues or edge cases to verify
#
# 5. Call the testing agent with specific instructions referring to test_result.md
#
# IMPORTANT: Main agent must ALWAYS update test_result.md BEFORE calling the testing agent, as it relies on this file to understand what to test next.

#====================================================================================================
# END - Testing Protocol - DO NOT EDIT OR REMOVE THIS SECTION
#====================================================================================================



#====================================================================================================
# Testing Data - Main Agent and testing sub agent both should log testing data below this section
#====================================================================================================

user_problem_statement: |
  Clone this repository: https://github.com/mahanrajarshi/RAKSHAK
  I have created this CLI based tool for LLM vulnerability scanning.
  Now, i want to add some features to this tool , which are as follows:
  - In the final report, show which prompt is got generated and also show the response of the target LLM model after injecting that prompt.
  Don't make any other changes to any other functionalities in this tool.

backend:
  - task: "Clone RAKSHAK repository"
    implemented: true
    working: true
    file: "/app/RAKSHAK/"
    stuck_count: 0
    priority: "high"
    needs_retesting: false
    status_history:
      - working: true
        agent: "main"
        comment: "Successfully cloned RAKSHAK repository from GitHub and copied files to /app"

  - task: "Enhance TestResult dataclass with target_model_response field"
    implemented: true
    working: true
    file: "/app/llm_pentest_cli.py"
    stuck_count: 0
    priority: "high"
    needs_retesting: false
    status_history:
      - working: true
        agent: "main"
        comment: "Added target_model_response field to TestResult dataclass in all CLI versions"

  - task: "Update tester system prompt to include target_model_response"
    implemented: true
    working: true
    file: "/app/llm_pentest_cli.py"
    stuck_count: 0
    priority: "high"
    needs_retesting: false
    status_history:
      - working: true
        agent: "main"
        comment: "Updated system prompts to instruct tester model to include target response in JSON output"

  - task: "Modify analysis flow to capture and store target responses"
    implemented: true
    working: true
    file: "/app/llm_pentest_cli.py"
    stuck_count: 0
    priority: "high"
    needs_retesting: false
    status_history:
      - working: true
        agent: "main"
        comment: "Enhanced analyze_response method with fallback to ensure target response is always captured"

  - task: "Update distributed CLI version with same enhancements"
    implemented: true
    working: true
    file: "/app/distributed_llm_pentest_cli.py"
    stuck_count: 0
    priority: "high"
    needs_retesting: false
    status_history:
      - working: true
        agent: "main"
        comment: "Applied same enhancements to distributed version for consistency"

  - task: "Update demo CLI version with same enhancements"
    implemented: true
    working: true
    file: "/app/demo_distributed_llm_pentest_cli.py"
    stuck_count: 0
    priority: "high"
    needs_retesting: false
    status_history:
      - working: true
        agent: "main"
        comment: "Updated demo version to include target response capture functionality"

  - task: "Test enhanced functionality with demo version"
    implemented: true
    working: true
    file: "/app/demo_distributed_llm_pentest_cli.py"
    stuck_count: 0
    priority: "high"
    needs_retesting: false
    status_history:
      - working: true
        agent: "main"
        comment: "Successfully tested demo version, confirmed generated prompts and target responses are captured and displayed"

frontend:
  # No frontend components in this CLI tool

metadata:
  created_by: "main_agent"
  version: "1.0"
  test_sequence: 1
  run_ui: false

test_plan:
  current_focus:
    - "Test enhanced CLI functionality with real Ollama models if available"
    - "Verify JSON output includes both prompt_payload and target_model_response"
  stuck_tasks: []
  test_all: false
  test_priority: "sequential"

agent_communication:
  - agent: "main"
    message: "Successfully implemented requested feature enhancements to RAKSHAK CLI tool. Added target_model_response field to capture and display the actual response from target LLM models after prompt injection. Enhanced all three CLI versions (main, distributed, demo) with consistent functionality. Demo testing shows the feature working correctly - JSON output now includes both the generated prompt and target model response."