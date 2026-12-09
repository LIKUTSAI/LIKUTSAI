# Fire detection system

An electronics project in my portfolio. The public project record currently identifies the project by title. Sensor selection, alarm behavior and test measurements remain undocumented here.


## Concept diagram

```mermaid
flowchart TD
    A[Flame sensor] --> B[Arduino samples signal]
    B --> C{Alarm threshold reached?}
    C -->|Yes| D[Activate alert]
    C -->|No| E[Continue monitoring]
    E --> B
```
