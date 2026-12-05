# Guía de configuración de fuentes locales TGCV

Borrador recuperado B06, PDF pp.25–29. No configura permisos reales ni autoriza acceso general al perfil. Rutas absolutas personales fuera de Git; los alias siguientes son propuesta de representación portable, no configuración ejecutable aprobada.

## Raíces y permisos
| Alias propuesto | Ubicación relativa al perfil local | Política | Destino |
|---|---|---|---|
| WEB | TGCV-web/ | Escritura controlada | Todos |
| DOWNLOADS | Downloads/ | Búsqueda selectiva solo lectura | SP3/SP4 |
| HISTORICAL | TGCV/ | Solo lectura selectiva | SP2/SP3/SP4 |
| RUST | RUST/dataset/ | Solo lectura | SP3 |
| SWIM | SWIM/ | Solo lectura | SP3 |
| CANVAS | TGCV-CANVAS-EVAL/ | Solo lectura, candidato | SP3/SP4 |
| FULLCHAIN | TGCV-FullChain-demo-20261019/ | Solo lectura | SP4 |
| LEARNING | TGCV-learning-preview-20261201/ | Solo lectura | SP2 |
| STRATUS | stratus-tgcv-trial/ | Consulta técnica opcional solo lectura | SP1/PT0.5 |
Resto del perfil fuera de alcance. Documentación histórica complementaria. No sincronizar indiscriminadamente repositorios locales, duplicar datos ni trasladarlos a GitHub. Configuración concreta no versionada; estructura, reglas e instrucciones sí versionadas. Único entorno activo de desarrollo WEB. La configuración de sandbox efectiva se verificará en PT0.5; esta guía no concede acceso por sí misma.

## Procedimiento de identificación (histórico, no ejecutar ahora)
PT0.3 identifica ubicaciones, SP3 inventaría material por matriz vigente. Búsqueda preliminar en DOWNLOADS por nombres tgcv, emp-1, collegemsg, rust, c09, c10, dataset, experiment, artifact, viatra, mt4, mt5, profundidad objetivo 5. Listar directorios inmediatos del perfil; inspeccionar únicamente raíces seleccionadas, excluir .git y node_modules del listado. Ejemplo portable corregido de agrupación find (propuesta técnica, no comando original literal):
```sh
find "$DOWNLOADS" -maxdepth 5 \( -iname '*tgcv*' -o -iname '*emp-1*' -o -iname '*collegemsg*' -o -iname '*rust*' -o -iname '*c09*' -o -iname '*c10*' -o -iname '*dataset*' -o -iname '*experiment*' -o -iname '*artifact*' -o -iname '*viatra*' -o -iname '*mt4*' -o -iname '*mt5*' \) 2>/dev/null | sort
```
Variables se definen localmente por responsable, no en Git. No calcular miles de hashes, descomprimir paquetes ni ejecutar experimentos en PT0.3. Nombres genéricos pueden quedar fuera; listado no verifica integridad. SP3 localizar por evidencia, verificar procedencia/identidad/integridad, registrar localizador relativo, permisos y faltantes. SP4 contrastar distribuciones con commits, contratos y pruebas, no seleccionar por nombre. No modificar originales. Stratus referencia Vitest/ESLint/controles, no sustituir Astro, importar dependencias/diseño ni atribuir LICENSE/CONTRIBUTING de plantilla a TGCV.

## Estado
Identificación de raíces concluida históricamente p29; no más búsquedas en esta fase. Configuración concreta y pruebas de permisos pendientes de recuperación de páginas posteriores. DEC-SP4-INTEGRATED-001 prevalece: no localizar caso clínico como requisito SP4; diseño funcional correspondencia VALUE/TGCV posterior.
