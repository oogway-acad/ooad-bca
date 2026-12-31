# Unit 3: Object Oriented Analysis — Summary

## Big ideas

- A **model** is a purposeful simplification of reality, classified by aspect, level and form. **No single model is sufficient.**
- A **domain model** is a visual dictionary of real-world conceptual classes, associations and attributes: a class diagram with **no operations, no software classes, no foreign keys**.
- An **activity diagram** shows a process: decisions choose one path, forks run paths in parallel, joins wait for all, partitions show who acts.
- An **SSD** shows, for one scenario, the system events actors send to the system as a **black box**; each is a system operation, named by **intent**.
- A **use-case realization** opens the black box: one design sequence diagram per system event; their classes and messages make the DCD.

## Key terms

| Term | Meaning |
|--------------------------|--------------------------------------------------------------|
| Conceptual class | idea, thing or object in the domain: symbol, intension, extension |
| Description class | info about a *kind* of thing (ProductDescription), kept even with no instances (Items) |
| Association | connection between classes the business must **remember**; named by a verb phrase |
| Multiplicity | how many linked instances **at a particular moment**: `1`, `0..1`, `*`, `1..*` |
| 100% rule / Is-a rule | all superclass attributes and associations apply / every subclass member is a superclass member |
| Composition | part belongs to one whole and lives and dies with it (filled diamond): Sale–SalesLineItem |
| System event / operation | external input an actor sends / what the system runs in response (same name) |
| Use-case realization | how collaborating objects carry out a use case: sequence + class diagrams |

## Methods and figures at a glance

- **Find classes:** reuse models; category list; noun phrases sorted into class, attribute, synonym, out of scope.
- **Key associations (Figure 3.7):** Register `1` *Captures* `*` Sale; Sale `1` *Contains* `1..*` SalesLineItem (composition); SalesLineItem `*` *Records-sale-of* `1` ProductDescription; Sale `1` *Paid-by* `0..1` Payment (a sale in progress is not paid yet).
- **Subclass only with a motivation:** extra attributes (CashPayment `amountTendered`), extra associations (CardPayment *Paid-with* Card), handled differently, or an animate thing. Payment is **abstract**.
- **SSD for Process Sale (Figure 3.11):** `MakeNewSale()`; loop `[more items]` `EnterItem(itemID, quantity)` → description, total; `EndSale()` → total with taxes; `MakePayment(amount)` → change due, receipt.
- **Instance SSD:** 4 × 25 + 3 × 60 + 2 × 45 = 370.00; VAT 13% = 48.10; total **418.10**; change from 500 = **81.90**.
- **Realization chain:** use case → SSD → system operations → (contracts) → one design sequence diagram each → DCD → code.

| | Domain model (OOA) | Design class diagram (OOD) | ER diagram (DBMS) |
|----------------|------------------------|------------------------------|---------------------|
| Describes | real-world concepts | software classes | database tables |
| Operations | never | methods, from messages received | no |
| Arrows | no | navigability (who calls whom) | no |
| Foreign keys | never: associations | no: references | yes |

## Mistakes to avoid

- Foreign keys (`saleID`, `registerNumber`) or methods (`Authorize()`) in a domain model: the line *is* the link; responsibilities are design.
- Every noun as a class: price and quantity are attributes; checkout and register are synonyms; Store is never named.
- Multiplicity over the whole lifetime: count links at one moment, and state the business rule.
- A decision where both paths must happen (use fork and join), incomplete guards at the boundary value, and a loop arrow straight into an action (re-enter through a merge).
- `:Sale` or `:ProductCatalog` inside an SSD, or device names like `ScanBarcode()`.

## Exam checklist

- I can define a model, a conceptual class, a description class and a system event, and fix a domain model with a foreign key and an operation (Q1–Q7). *(2 marks)*
- I can explain types of model, finding classes, the 100% and Is-a rules, and sequence diagrams vs use cases, and draw an SSD for an ATM (Q8–Q12). *(5 marks)*
- I can model a case (domain model, SSD), draw an activity diagram with partitions and fork/join, and explain use-case realization (Q13–Q15). *(10 marks)*
