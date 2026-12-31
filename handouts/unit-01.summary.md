# Unit 1: Introduction — Summary

## Big ideas

- **OOA** describes the concepts of the problem domain (use cases, domain model). **OOD** gives software objects responsibilities (class and interaction diagrams). **OOP** writes those objects in code. Real projects repeat the three in short cycles.
- Give each job to the object that has the information: `SalesLineItem` works out its subtotal; `Sale` works out the subtotal, VAT and total.
- OO decomposes a system by **things** (concepts); structured development by **steps** (functions on shared data). Things change less often, so OO structures stay stable when requirements change.
- Objects hide their data behind an interface (encapsulation), keep only what matters (abstraction), fall into kinds and parts (hierarchy), answer the same message in their own ways (polymorphism), and work by sending messages (interaction).

## Key terms

| Term | Meaning |
|------------------|--------------------------------------------------------------|
| OOA / OOD / OOP | study the domain's concepts / plan collaborating software objects / implement them as cooperating objects |
| Problem domain | the real-world area the software serves |
| Object | a thing with state, behavior and identity |
| Class | a description of a set of similar objects, its instances |
| Abstraction | showing only the characteristics that matter for a given purpose |
| Encapsulation | keeping data and operations together and hiding the inner details |
| Invariant | a rule that must always be true for an object, e.g. "quantity ≥ 1" |
| Modularity | dividing a system into cohesive, loosely coupled modules |
| Hierarchy | a ranking of abstractions: "is-a" (generalization) or "part-of" (aggregation) |
| Polymorphism | one message, different behavior in different classes |
| Interface / implementation | outside view (operations offered) / inside view (hidden data and code) |
| Object interaction, message | objects working together; a message asks another object to run an operation |

## Programs at a glance

| Program | Shows | Key result |
|--------------------------|------------------------------|----------------------------------|
| 1.1 `Sale`, `SalesLineItem` | OOD → OOP: the sale works out its own total | 4 × 25 + 290 = 390.00; VAT 50.70; total **440.70** |
| 1.2 `a`, `b`, `c` | identity vs equal state | `a == b` False, `a == c` True; prints 50, 45 |
| 1.3 `Sale` with private list | encapsulation guards two invariants | both bad calls rejected; 3 × 60 = **180.00** |
| 1.4 `Payment` and subclasses | hierarchy + polymorphism (`Authorize()`) | change from 500 on 418.10 = **81.90** |
| 1.5 `ITaxCalculator` | interface vs implementation | 2 × 150: VAT **339.00**, no tax **300.00** |
| 1.6 `Register`, catalog | object interaction (Process Sale) | 370.00 + 48.10 = **418.10**; change 81.90 |

Figure 1.6 notation: hollow triangle = "is a kind of"; filled diamond = "is made of" (composition); plain arrow = only "refers to". We write `MakeNewSale()` (C# PascalCase); Larman writes `makeNewSale()`.

## Mistakes to avoid

- "OOAD means drawing UML." Diagrams only record the thinking; the work is deciding which object is responsible for what.
- "Equal data means the same object." `a == b` is False for two objects with equal state: identity decides.
- "Encapsulation = a getter and setter for every field." A public setter protects nothing; offer meaningful operations (`AddLineItem`, `Complete`).
- "Abstraction and encapsulation are the same." Abstraction *chooses* what is seen; encapsulation *hides and protects* the rest.
- "`SalesLineItem` inherits from `Sale`." A line item is a *part* of a sale, not a *kind* of sale.

## Exam checklist

- I can define OOA, OOD and OOP, list the three properties of an object, and tell a class from an object with an example. *(2 marks)*
- I can predict the output of Program 1.2 or Q7 and explain it with identity; I can say which concept a public field weakens. *(2 marks)*
- I can compare structured and OO development on at least three criteria, and explain encapsulation or hierarchy with a C# or POS example. *(5 marks)*
- I can judge a badly designed class for encapsulation and cohesion and propose a better split (Q12). *(5 marks)*
- I can explain the basic concepts with POS examples, and model a new case (classes, is-a, part-of, payment sketch, OOA/OOD/OOP) as in Q14. *(10 marks)*
