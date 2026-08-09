# 🤖 Multi-Agent AI Content Generator

A multi-agent AI application built with **CrewAI and Groq** that uses specialized AI agents to generate structured and professional technical content.

The project demonstrates how AI agents can be assigned specific roles and coordinated through a sequential workflow using CrewAI.

---

## 🚀 Project Overview

Traditional LLM applications often rely on a single agent to perform an entire task.

This project explores a **multi-agent approach**, where different responsibilities can be divided among specialized agents.

The workflow is orchestrated using **CrewAI**, while **Groq** provides fast LLM inference.

### Core Workflow
# 🤖 Multi-Agent AI Content Generator

A multi-agent AI application built with **CrewAI and Groq** for generating structured and professional technical content using AI agents.

This project demonstrates how CrewAI can orchestrate AI agents and tasks to automate technical content generation using Large Language Models (LLMs).

---


## 🏗️ Architecture

```text
                    ┌──────────────────────┐
                    │      User Input      │
                    │                      │
                    │   Technical Topic    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │       CrewAI         │
                    │   Agent Orchestration│
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    AI Researcher    │
                    │                      │
                    │ • Analyzes topic     │
                    │ • Generates insights │
                    │ • Structures output  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      Groq LLM        │
                    │                      │
                    │  Fast LLM Inference  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Final Output      │
                    │                      │
                    │ Structured Technical │
                    │     Explanation      │
                    └──────────────────────┘
