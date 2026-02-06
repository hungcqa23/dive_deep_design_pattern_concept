# Design Pattern Learning Concept

Roadmap from beginner to senior for practical design pattern mastery.

## How to Use This Plan
- Follow phases in order.
- Practice with small coding/refactor exercises, not only reading.
- Move to next phase only after passing exit criteria.
- Update `PROGRESS.md` weekly and `SESSION_LOG.md` each session.

## Phase 0: Pattern Thinking Foundations (3-5 days)
Goal: Understand when and why patterns exist.

Core topics:
- Code smell awareness: tight coupling, duplicated condition trees, rigid class growth.
- Principles baseline: composition over inheritance, open/closed idea, separation of concerns.
- Pattern anatomy: intent, context, participants, tradeoffs.
- Anti-pattern mindset: over-engineering and premature abstraction.

Mini project:
- Refactor one messy module and document the before/after design pain.

Exit criteria:
- Explain when not to use a pattern.
- Identify at least three code smells that patterns can reduce.
- Describe pattern intent without naming implementation details first.

## Phase 1: Creational Patterns (2-3 weeks)
Goal: Control object creation and construction complexity.

Core topics:
- Singleton (and why it is often risky).
- Factory Method.
- Abstract Factory.
- Builder.
- Prototype.

Mini project:
- Notification system supporting multiple providers with factory/builder.

Exit criteria:
- Choose the right creation pattern for a given constraint.
- Explain tradeoffs between Factory Method and Abstract Factory.
- Build one extensible object-creation flow without long `if/else` trees.

## Phase 2: Structural Patterns (2-3 weeks)
Goal: Compose objects/interfaces cleanly without breaking existing code.

Core topics:
- Adapter.
- Facade.
- Decorator.
- Composite.
- Proxy.
- Bridge.
- Flyweight (optional advanced).

Mini project:
- Wrap a third-party API and expose a stable internal interface.

Exit criteria:
- Distinguish Decorator vs Proxy vs Facade in real scenarios.
- Integrate one incompatible API using Adapter.
- Reduce direct dependencies across modules.

## Phase 3: Behavioral Patterns (3-4 weeks)
Goal: Improve communication and responsibility flow between objects.

Core topics:
- Strategy.
- Observer.
- Command.
- State.
- Template Method.
- Chain of Responsibility.
- Mediator.
- Iterator, Visitor, Memento (optional advanced set).

Mini project:
- Order workflow engine with state transitions and pluggable strategies.

Exit criteria:
- Replace at least one complex conditional flow with Strategy or State.
- Build one event-driven flow with Observer.
- Explain tradeoffs between Chain of Responsibility and direct orchestration.

## Phase 4: Applied Pattern Architecture (4-6 weeks)
Goal: Use patterns as architecture tools, not isolated textbook snippets.

Core topics:
- Pattern composition (combining patterns safely).
- Refactoring legacy code into pattern-based modules.
- Domain-oriented pattern selection by constraints.
- Testing patterns: behavior contracts and boundaries.
- Performance and complexity tradeoffs.

Mini project:
- Refactor a medium-size service and justify pattern decisions in a short ADR.

Exit criteria:
- Present pattern decisions with clear alternatives and tradeoffs.
- Demonstrate measurable improvement (testability, extensibility, readability).
- Avoid unnecessary abstractions.

## Phase 5: Senior Design Pattern Capability (ongoing)
Goal: Make pragmatic, team-level pattern decisions at scale.

Core topics:
- Pattern selection under business constraints.
- Evolution strategy: remove patterns when complexity decreases.
- Team standards for naming, layering, and review.
- Mentoring others on tradeoff-driven design.

Senior capstone:
- Design and lead a production-grade module using multiple patterns intentionally,
- include tests, operational concerns, and refactor playbook.

Senior readiness checks:
- Can justify why a pattern should or should not be used.
- Can detect over-patterning and simplify.
- Can coach others with clear design reasoning.

## Weekly Learning Rhythm
- 4-5 study sessions per week (45-90 min each).
- 60% practice/refactor, 25% review, 15% theory.
- End each week with:
- one pattern comparison note,
- one refactor summary,
- one lesson learned about tradeoffs.

## Milestones
- Milestone A: Pattern mindset foundation (end of Phase 0).
- Milestone B: Creational and structural fluency (end of Phase 2).
- Milestone C: Behavioral orchestration fluency (end of Phase 3).
- Milestone D: Applied architecture depth (end of Phase 4).
- Milestone E: Senior tradeoff ownership (Phase 5 ongoing).
