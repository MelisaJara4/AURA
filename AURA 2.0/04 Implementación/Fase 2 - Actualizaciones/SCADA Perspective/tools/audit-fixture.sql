CREATE TABLE audit_events (
    id INTEGER PRIMARY KEY,
    event_timestamp INTEGER NOT NULL,
    actor TEXT NOT NULL,
    action TEXT NOT NULL,
    action_target TEXT NOT NULL,
    action_value TEXT NOT NULL
);
INSERT INTO audit_events (event_timestamp, actor, action, action_target, action_value) VALUES
    (1798106400000, 'sim_operador', 'Simulación', 'Sesión de banco', 'Inicio'),
    (1798106520000, 'sim_mantenimiento', 'Simulación', 'STAT_BLUE_CNT', '12'),
    (1798106640000, 'sim_operador', 'Simulación', 'SCD_EST_ALM', 'Activo'),
    (1798106820000, 'sim_operador', 'Simulación', 'SCD_EST_ALM', 'Inactivo');
