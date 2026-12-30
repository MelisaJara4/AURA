SELECT
    strftime('%Y-%m-%d %H:%M:%S', event_timestamp / 1000, 'unixepoch') AS "Fecha/Hora UTC",
    actor AS "Usuario",
    action AS "Acción",
    action_target AS "Elemento",
    action_value AS "Valor"
FROM audit_events
WHERE (coalesce(:usuario, '') = '' OR actor = :usuario)
  AND (:fechaInicio IS NULL OR event_timestamp >= CAST(:fechaInicio AS INTEGER))
  AND (:fechaFin IS NULL OR event_timestamp <= CAST(:fechaFin AS INTEGER))
ORDER BY event_timestamp DESC, id DESC
LIMIT 500;
