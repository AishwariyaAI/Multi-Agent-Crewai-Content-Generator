# 🤖 Multi-Agent AI Content Generator

A multi-agent AI application built with **CrewAI and Groq** that uses specialized AI agents to generate structured and professional technical content.

The project demonstrates how AI agents can be assigned specific roles and coordinated through a sequential workflow using CrewAI.

---

## 🚀 Project Overview

Traditional LLM applications often rely on a single agent to perform an entire task.

This project explores a **multi-agent approach**, where different responsibilities can be divided among specialized agents.

The workflow is orchestrated using **CrewAI**, while **Groq** provides fast LLM inference.

### Core Workflow

```text
User Topic
     │
     ▼
  CrewAI
     │
     ▼
AI Researcher
     │
     │ Research / Analysis
     ▼
Research Output
     │
     │ Context
     ▼
Technical Writer
     │
     │ Content Generation
     ▼
Professional Technical Blog
