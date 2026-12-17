# BE-12 · Diagramas técnicos

Vistas recuperadas del Plan Maestro; diseño, no infraestructura ejecutada.

### D-ARQ-04 · Arquitectura del motor de sincronización

```mermaid
flowchart TD
  subgraph L1["1 · Fuente editorial canónica"]
    M["Manuscritos ES/EN y síntesis"]
    R["Registro editorial y actas de aprobación"]
    A["Ilustraciones, glosario y bibliografía"]
  end
  M --> S
  R --> S
  A --> S
  subgraph L2["2 · Motor de sincronización en desarrollo"]
    S["Admisión y recuperación de revisión Git exacta"]
    S --> T["Inventario e identidad bilingüe"]
    T --> U["Transformación determinista Markdown/MDX"]
    U --> V["Resolver rutas, anclajes y referencias"]
    V --> W["Adaptar activos y generar índices"]
    W --> X["Manifiesto y grafo de dependencias"]
  end
  subgraph L3["3 · Integración Astro/Starlight"]
    G["Derivados versionados ES/EN"]
    C["Componentes Book Experience BE-01–11"]
    I["Candidato web integrado"]
    G --> I
    C --> I
  end
  X --> G
  X --> Q
  I --> Q
  subgraph L4["4 · Validación y aceptación"]
    Q["Fidelidad, integridad, build, accesibilidad y regresiones"]
    Q --> D{"QA y aceptación favorables"}
    D -->|No| STOP["STOP · Corregir en origen responsable"]
    D -->|Sí| P["Versión integrada aceptada"]
  end
  P --> F["F5 · Autorización separada y transferencia a producción"]
  classDef tg fill:#EEF4F3,stroke:#176B78,color:#242B31
  classDef cv fill:#FBF5EE,stroke:#9C542F,color:#242B31
  class M,R,A,S,T,U,V,W,X tg
  class G,C,I,Q,D,STOP,P,F cv
```


### D-ARQ-05 · Ciclo operativo y mantenimiento

```mermaid
flowchart TD
  A["Revisión editorial autorizada"] --> B["Book Sync · Rama aislada"]
  B --> C["Inventario y comparación con manifiesto anterior"]
  C --> D{"Modo de generación"}
  D -->|Completa| E["Regenerar corpus admitido"]
  D -->|Incremental| F["Calcular cierre de dependencias afectadas"]
  E --> G["Derivados y manifiesto"]
  F --> G
  G --> H["Book Validation · Fidelidad y QA integrado"]
  H --> I{"Controles favorables"}
  I -->|No| J["STOP · Informe de diferencias"]
  I -->|Sí| K["Aceptación de Dirección"]
  K --> L["Versión integrada"]
  L --> M{"Autorización de publicación"}
  M -->|No| N["Custodia sin publicar"]
  M -->|Sí| O["Web Release · F5"]
  O --> P["Producción autónoma y dominio"]
  classDef tg fill:#EEF4F3,stroke:#176B78,color:#242B31
  classDef cv fill:#FBF5EE,stroke:#9C542F,color:#242B31
  class A,B,C,D,E,F,G,H,I,J,K,L,M,N tg
  class O,P cv
```

