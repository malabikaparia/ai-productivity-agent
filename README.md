# 🤖 AI Productivity Agent

A modular AI-style assistant that processes natural language input to track expenses, manage tasks, and provide decision-based suggestions using session-based memory.
## 🚀 Key Capabilities Demonstrated

- Natural language parsing
- Session-based memory
- Expense analytics
- Task prioritization
- Decision-making engine

---

## 🚀 Features

- 💰 Expense tracking from natural language (e.g., "spent 2k on shopping")
- 🧠 Task detection with urgency (e.g., "test tomorrow")
- 📊 Category-wise spending analytics
- ⚠️ Smart decision suggestions based on context
- 🗂️ Session-based memory (create, load, delete sessions)

---

## 🎬 Demo

### 1. Expense tracking + urgent task detection

**Input**
 Spent 2k on shopping, 100 for coffee and have a test tomorrow
**Output**
 💰 Expenses logged:
 ₹2000 (shopping)
 ₹100 (coffee)
 💵 Total spent (this entry): ₹2100
 📊 Session Category Spending:
 Shopping: ₹2000
 Coffee: ₹100
 📝 Tasks added:
 Prepare for test
 🤖 Suggestion:
 ⚠️ Do this now: Prepare for test (deadline near)

---

### 2. Multiple inputs in one session

**Input 1**
 Spent 250 on coffee

**Input 2**
 Spent 50 for travel and i have test tonight

**Output (after second input)**
 📊 Session Category Spending:
 Travel: ₹500
 Coffee: ₹300
 📝 Tasks added:
 Complete assignment
 🤖 Suggestion:
 ⚠️ Do this now: Complete assignment (deadline near)

---

### 3. Multiple tasks in a single input

**Input**
 Have a test and assignment tomorrow
**Output**
 📝 Tasks added:
 Prepare for test
 Complete assignment
 🤖 Suggestion:
 ⚠️ Do this now: Prepare for test (deadline near)

---

### 4. Expense insights

**Input**
 Spent 3k on shopping and 200 on travel
**Output**
 📊 Session Category Spending:
 Shopping: ₹3000
 Travel: ₹2000
 ⚠️ Highest spending: shopping (₹3000)
 🤖 Suggestion:
 💸 Total spending ₹5000. Consider reducing expenses.

---

### 5. Session management
 1. Start new session
 2. Load previous session
 3. Delete session
 4. Exit
Ensures clean session management and prevents cross-session data contamination.

---

## 📸 Demo
1. Full Agent Workflow
 Tracks expenses, detects tasks, and provides intelligent suggestions from a single input.

2. Multi-step Session Memory
 Demonstrates how the agent maintains state across multiple inputs and updates insights dynamically.

---

## 🏗️ Architecture

Input → Parsing → Actions → Memory → Decision Engine → Output

---

## ⚙️ Run Locally
```bash
python main.py