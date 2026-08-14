# Debug Session: black-friday-nameerror
- **Status**: [OPEN]
- **Issue**: `notebooks/entrenamiento.ipynb` falla con `NameError: name 'black_fridays_df' is not defined` en la celda del grafico de Black Friday.
- **Debug Server**: N/A
- **Log File**: N/A

## Reproduction Steps
1. Abrir `notebooks/entrenamiento.ipynb`.
2. Ejecutar la celda que agrupa `ventas_por_fecha`.
3. Observar el `NameError` al evaluar `black_fridays_df.loc[...]`.

## Hypotheses & Verification
| ID | Hypothesis | Likelihood | Effort | Evidence |
|----|------------|------------|--------|----------|
| A | La celda guardada sigue usando `black_fridays_df` sin construirlo antes | High | Low | Pending |
| B | Jupyter esta ejecutando una version vieja del notebook en memoria | High | Low | Pending |
| C | `fechas_eventos_df` no existe en el orden de ejecucion actual | Medium | Low | Pending |
| D | El bloque depende de una variable global y deberia reconstruirla localmente | High | Low | Pending |

## Log Evidence
- Sin instrumentacion. El fallo es deterministico y visible en el source guardado del notebook.

## Verification Conclusion
- Pendiente.
