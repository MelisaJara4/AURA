SELECT
	strftime('%Y-%m-%d %H:%M:%S', event_timestamp / 1000, 'unixepoch', 'localtime') AS "Fecha/Hora",
	actor AS "Usuario",
	action AS "Acción",
	action_target AS "Elemento",
	action_value AS "Valor"
FROM audit_events
WHERE 
    (:usuario IS NULL OR :usuario = '' OR actor = :usuario)
AND 
    (:fechaInicio IS NULL OR :fechaInicio = '' 
     OR CAST(event_timestamp AS INTEGER) >= CAST(:fechaInicio AS INTEGER))
AND 
    (:fechaFin IS NULL OR :fechaFin = '' 
     OR CAST(event_timestamp AS INTEGER) <= CAST(:fechaFin AS INTEGER))
ORDER BY CAST(event_timestamp AS INTEGER) DESC;
