# TGCV — Línea base técnica y visual

## 1. Referencia de desarrollo

Repositorio jcarmonabastida-pixel/TGCV. Rama strategy/tgcv-web-master. Home implementada en ec78d8089; base remota auditada ff23f832e (docs(web): record post-relocation link verification and current hashes). Proyecto web/, WSL Ubuntu, revisión http://localhost:4321. Utilizar la raíz local del repositorio como directorio de trabajo.

## 2. Arquitectura y versiones verificadas en la base

| Tecnología | Versión |
|---|---|
| Astro | 7.4.14 |
| Starlight | 0.43.2 |
| IBM Plex Sans | 5.3.0 |
| Markdown Remark | 7.3.0 |
| Node.js requerido | >=22.23.4 |

Starlight integrado en astro.config.mjs con configuración inicial mínima. Estructura en Source Inventory. Existe web/AGENTS.md, no AGENTS.md raíz en la base.

| Comando desde web/ | Función |
|---|---|
| npm run dev | Servidor de desarrollo |
| npm run build | Compilación |
| npm run preview | Previsualización de compilación |
| npm run astro | Acceso a Astro CLI |

No existen scripts específicos de pruebas, linting o comprobación de tipos en package.json en la base auditada. Evaluar en preparación del entorno.

## 3. Procedimiento de sincronización segura

Desde la raíz local TGCV-web en WSL:

```bash
printf '\n--- Estado local ---\n'
git status -sb
printf '\n--- Rama actual ---\n'
git branch --show-current
printf '\n--- Último commit local ---\n'
git log -1 --oneline
printf '\n--- Actualizar referencias remotas ---\n'
git fetch origin
printf '\n--- Último commit remoto web ---\n'
git log -1 --oneline origin/strategy/tgcv-web-master
printf '\n--- Diferencias local/remoto ---\n'
git rev-list --left-right --count HEAD...origin/strategy/tgcv-web-master
```

Fetch actualiza referencias, no modifica archivos de trabajo ni fusiona. Comprobar rama correcta, árbol limpio, ausencia de commits locales pendientes y ausencia de divergencia antes de sincronizar. Si no se cumplen, detener y resolver.

```bash
git pull --ff-only origin strategy/tgcv-web-master
printf '\n--- Estado tras sincronización ---\n'
git status -sb
printf '\n--- Último commit local ---\n'
git log -1 --oneline
printf '\n--- Diferencias local/remoto ---\n'
git rev-list --left-right --count HEAD...origin/strategy/tgcv-web-master
printf '\n--- Documentación web vigente ---\n'
ls -la 06_WEB/
printf '\n--- Archivo del 4 de diciembre ---\n'
ls -la 06_WEB/archive/2026-12-04/
```

Resultado esperado: HEAD coincide con referencia remota, diferencias 0 0, árbol limpio, cinco maestros y archivo histórico correctamente ubicado en la base original. No crear ramas nuevas ni modificar main para esta sincronización.

## 4. Resultado de PT0.1 en el punto de control

| Comprobación | Resultado observado |
|---|---|
| Rama local | strategy/tgcv-web-master |
| Árbol inicial | Limpio |
| Commit local inicial | 34461caed |
| Commit remoto | ff23f832e |
| Commits locales/remotos pendientes | 0 / 8 |
| Divergencia | Ninguna |
| Sincronización | Fast-forward 34461caed..ff23f832e |
| Cambios incorporados | 31 archivos, 285 inserciones, 95 eliminaciones |
| Estado final | Limpio, 0 / 0 |
| Maestros y archivo | Verificados en listado local |
| Compilación local | Pendiente |

Referencias actualizadas durante fetch: main eb17f4049; research/c10-s-accessibility-value-prototype b0919caed; strategy/transformational-value-learning fc7e6afbe; etiqueta c10s-direct-zt-confirmatory-evidence. Son referencias observadas en la auditoría inicial, no afirmaciones sobre su estado remoto actual.

La auditoría remota no modificó GitHub. La sincronización no generó commit de fusión. La compilación local y la línea base visual deben verificarse antes de declarar cerrado PT0.1 y PT0.6 respectivamente.
