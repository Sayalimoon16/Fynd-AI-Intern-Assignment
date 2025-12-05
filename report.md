# Fynd AI Intern — Short Report

## Task 1 - Prompting
Implemented three prompt styles:
- Prompt A: Direct JSON output
- Prompt B: Chain-of-thought then JSON
- Prompt C: Rubric-based mapping

Evaluation metrics to include:
- Accuracy (gold vs predicted)
- JSON validity rate
- Stability across repeated runs

## Task 2 - Dashboards
- User Dashboard: submit rating + review, receive AI response.
- Admin Dashboard: view all submissions, AI summary, AI actions, simple analytics.

## Notes
- Replace LLM stub with your API calls.
- Use temperature=0 for deterministic mapping tasks.
- Store data in data/submissions.csv for both apps to share.

