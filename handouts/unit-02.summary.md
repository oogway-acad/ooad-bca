# Unit 2: Unified Modeling Language (UML) — Summary

## Big ideas

- **UML** is the standard graphical *language* for visualizing, specifying, constructing and documenting software: not a method, not a programming language.
- UML merged **Booch**, **OMT** (Rumbaugh) and **OOSE** (Jacobson) at Rational, 1994–1997; the **OMG adopted UML 1.1 in 1997**. Building blocks: things, relationships, diagrams; the **symbol at the end of a line** carries the meaning.
- «include» is mandatory shared behavior (arrow **from** the base); «extend» is optional behavior at an extension point (arrow **to** the base, which does not know it). Generalization (bottom-up) and specialization (top-down) are one "is a kind of" relationship.
- The **UP** builds software in short timeboxed iterations, each ending in working software, risk first.

## Key terms

| Term | Meaning |
|--------------------------|--------------------------------------------------------------|
| Model / artifact | simplified description for a purpose / any information a project produces |
| Stereotype, tagged value, constraint | «new kind of element», `{name = value}`, `{rule that must hold}` |
| Multiplicity | how many objects at one end of an association: `1`, `0..1`, `*`, `1..*` |
| Structure / behavior diagram | shows what exists / shows what happens over time |
| Include / extend | base always runs another use case / optional behavior at an extension point |
| Iteration, timeboxing | short fixed-length mini-project ending in working software; date fixed, work moves. Iterative = refine; incremental = add |

## Notation and code at a glance

| Relationship | Drawn as | POS example | Usual C# |
|--------------------|---------------------|----------------------------------|--------------------------------|
| Association | solid line | Register — ProductCatalog | a field (reference) |
| Aggregation | hollow ◇ | Promotion ◇— Product | list made elsewhere |
| Composition | filled ◆ | Sale ◆— SalesLineItem | private list it creates |
| Generalization | △ at parent | CashPayment → Payment | `: Payment` |
| Realization | dashed, △ | VatCalculator ⇢ ITax… | `: ITaxCalculator` |
| Dependency | dashed arrow | Sale ⇢ ITaxCalculator | a parameter |

- **Program 2.1:** 4 × 25 + 2 × 45 = 190; VAT 24.70; total **NPR 214.70**; change from 500 = **285.30**.
- **Program 2.2:** the perishable subclass overrides `PriceOn`: milk NPR 110 on its expiry day prints **88.00**.
- **14 diagrams:** 7 structure (class, object, package, component, composite structure, deployment, profile); 7 behavior (use case, activity, state machine; interaction: sequence, communication, overview, timing).

| Phase | Main goal | Milestone (decision) | POS plan, 3-week iterations |
|------------------|-----------------------------|----------------------------------|------------------------------|
| Inception | vision, feasibility | Lifecycle Objectives | I1: week 1 |
| Elaboration | architecture, high risks | Lifecycle Architecture | E1, E2: week 7 |
| Construction | build the rest | Initial Operational Capability | C1–C3: week 16 |
| Transition | deploy to users | Product Release | T1: week 19 |

## Mistakes to avoid

- "UML is a method." It is a language; the UP is a process that uses it.
- A diamond for every "has". A parameter only is a **dependency**; a lasting non-whole–part link is a plain **association** (safer than a wrong diamond).
- The generalization triangle at the child: it sits at the **parent**.
- «extend» read as Java `extends`: it is optional behavior at an extension point. Activity diagram = *what* steps; sequence diagram = *who* asks whom.
- UP phases as waterfall stages: every phase codes and tests; elaboration ends with tested code.

## Exam checklist

- I can define UML, name the three amigos and the three building blocks, and say what a stereotype is (Q1, Q2, Q4). *(2 marks)*
- I can tell aggregation from composition, read a relationship from C#, and give include/extend arrows (Q3, Q5, Q7). *(2 marks)*
- I can explain UML history, the 14 diagrams, the subclass rules, and UP vs waterfall (Q8–Q11). *(5 marks)*
- I can describe the UP phases and milestones, and model a case with use cases, classes and an iteration plan (Q12, Q13). *(10 marks)*
