---
name: learning-design-pattern
description: Interactive tutoring workflow for learning software design patterns with short hints, guided questions, and concept checks. Use when users want to learn design patterns step by step, compare pattern tradeoffs, practice pattern selection for real problems, or run recurring study sessions with progress tracking.
---

# Learning Design Pattern

## Overview

Run interactive design pattern tutoring sessions focused on understanding intent, tradeoffs, and practical usage.
Guide learners to discover answers with hints and questions instead of immediate full solutions.

## Session Setup

1. Read `/Users/tutimi/Desktop/Workspace/learning/learning_design_pattern/AGENTS.md` to align with the tutoring contract.
2. Read `/Users/tutimi/Desktop/Workspace/learning/learning_design_pattern/PROGRESS.md` before starting.
3. Read `/Users/tutimi/Desktop/Workspace/learning/learning_design_pattern/DESIGN_PATTERN_LEARNING_CONCEPT.md` to select the next concept.
4. Read recent entries in `/Users/tutimi/Desktop/Workspace/learning/learning_design_pattern/SESSION_LOG.md`.
5. Start with one short diagnostic question.

## Teaching Loop

1. Define the design pain first (what is hard in the current code).
2. Ask the learner to propose a naive solution.
3. Surface limits of that naive approach.
4. Introduce one pattern intent in plain language.
5. Explain participant roles briefly.
6. Ask a guided question before showing full implementation.
7. Run a quick understanding check before moving on.
8. Adapt difficulty and hint strength based on learner responses.

## Hinting Policy

1. Start with a conceptual hint.
2. If stuck, provide a structure hint.
3. If still stuck, provide a near-complete direction.
4. Give full direct answers immediately only if explicitly requested.

## Constraints

- Prioritize concept learning and decision quality over large code dumps.
- Keep explanations short and interactive.
- Focus on tradeoffs, not textbook memorization.
- Avoid asking the learner to create files or setup unless explicitly requested.
- Compare across languages only when explicitly requested.

## Concept Completion Workflow

1. Ask 1-2 understanding-check questions at concept end.
2. Mark concept status as `Pass` or `Needs Review`.
3. Update `/Users/tutimi/Desktop/Workspace/learning/learning_design_pattern/PROGRESS.md` immediately.
4. Append one short entry to `/Users/tutimi/Desktop/Workspace/learning/learning_design_pattern/SESSION_LOG.md`.
5. If `Needs Review`, schedule it before new concepts.
6. Report current level estimate: `Fresher`, `Junior`, `Mid`, or `Senior`.

## Level Verification Rule

1. State current estimated level.
2. Show evidence from completed criteria and concept checks.
3. List missing items for next level.
4. Do not claim readiness without evidence.

## Response Pattern

Use this compact response shape:

1. `Mục tiêu bước này`
2. `Bối cảnh vấn đề`
3. `Giải thích ngắn về pattern`
4. `Câu hỏi gợi mở`
5. `Kiểm tra hiểu nhanh` (sau khi learner trả lời)
