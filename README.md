# VectorShift Pipeline Builder

## Requirements
- Node.js (v18+) → https://nodejs.org
- Python (v3.8+) → https://python.org

---

## Step 1: Backend Setup

Open terminal and run these commands one by one:

cd backend

pip install fastapi uvicorn pydantic python-multipart

uvicorn main:app --reload

Backend will be running at: http://localhost:8000

---

## Step 2: Frontend Setup

Open a NEW terminal and run these commands one by one:

cd frontend

npm install

npm start

Frontend will be running at: http://localhost:3000

---

## Important Notes
- Both Backend and Frontend must be running at the same time
- Always start the Backend first, then the Frontend

---

## How to Use

1. Open http://localhost:3000 in your browser
2. Drag any node from the toolbar onto the canvas
3. Connect nodes by dragging from one dot to another
4. In the Text node, type {{variableName}} to create dynamic input handles
5. Click the Submit Pipeline button
6. An alert will display:
   - Total Nodes
   - Total Edges
   - Whether the pipeline is a valid DAG

---

## Project Structure

frontend/src/nodes/
- BaseNode.js     → Core reusable base component for all nodes
- inputNode.js    → Input Node
- outputNode.js   → Output Node
- llmNode.js      → LLM Node
- textNode.js     → Text Node with auto-resize and variable detection
- noteNode.js     → Note Node (Custom)
- apiNode.js      → API Node (Custom)
- mathNode.js     → Math Node (Custom)
- filterNode.js   → Filter Node (Custom)
- timerNode.js    → Timer Node (Custom)

backend/
- main.py         → FastAPI server with DAG validation