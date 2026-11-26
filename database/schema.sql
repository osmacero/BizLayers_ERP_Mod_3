CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,

    rol VARCHAR(20) NOT NULL
        CHECK (rol IN ('manager', 'consultor')),

    tarifa_hora NUMERIC(12, 2) NOT NULL DEFAULT 0
        CHECK (tarifa_hora >= 0),

    fecha_registro TIMESTAMP WITH TIME ZONE
        NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nit_o_rut VARCHAR(50) NOT NULL UNIQUE,
    razon_social VARCHAR(150) NOT NULL,
    pais VARCHAR(80) NOT NULL
);

CREATE TABLE proyectos (
    id SERIAL PRIMARY KEY,

    cliente_id INT NOT NULL
        REFERENCES clientes(id),

    nombre_proyecto VARCHAR(150) NOT NULL,

    presupuesto_total NUMERIC(14, 2) NOT NULL
        CHECK (presupuesto_total >= 0),

    estado VARCHAR(20) NOT NULL DEFAULT 'Planificación'
        CHECK (estado IN ('Planificación', 'Activo', 'Cerrado'))
);

CREATE TABLE asignaciones (
    id SERIAL PRIMARY KEY,

    proyecto_id INT NOT NULL
        REFERENCES proyectos(id),

    consultor_id INT NOT NULL
        REFERENCES usuarios(id),

    horas_asignadas INT NOT NULL
        CHECK (horas_asignadas > 0),

    UNIQUE (proyecto_id, consultor_id)
);

CREATE TABLE reportes_horas (
    id SERIAL PRIMARY KEY,

    asignacion_id INT NOT NULL
        REFERENCES asignaciones(id),

    fecha_gasto DATE NOT NULL,

    horas_trabajadas INT NOT NULL
        CHECK (horas_trabajadas > 0 AND horas_trabajadas <= 12),

    descripcion_tareas TEXT NOT NULL,

    estado_aprobacion VARCHAR(20) NOT NULL DEFAULT 'Pendiente'
        CHECK (
            estado_aprobacion IN (
                'Pendiente',
                'Aprobado',
                'Rechazado'
            )
        )
);

CREATE TABLE facturas (
    id SERIAL PRIMARY KEY,

    proyecto_id INT NOT NULL
        REFERENCES proyectos(id),

    numero_factura VARCHAR(50) NOT NULL UNIQUE,

    monto_facturado NUMERIC(14, 2) NOT NULL
        CHECK (monto_facturado > 0),

    fecha_emision DATE NOT NULL DEFAULT CURRENT_DATE,

    estado_pago VARCHAR(20) NOT NULL DEFAULT 'Pendiente'
        CHECK (estado_pago IN ('Pendiente', 'Pagada'))
);

-- =========================================================
-- ÍNDICES
-- =========================================================

CREATE INDEX idx_proyectos_cliente_id
    ON proyectos(cliente_id);

CREATE INDEX idx_asignaciones_proyecto_id
    ON asignaciones(proyecto_id);

CREATE INDEX idx_asignaciones_consultor_id
    ON asignaciones(consultor_id);

CREATE INDEX idx_reportes_horas_asignacion_id
    ON reportes_horas(asignacion_id);

CREATE INDEX idx_reportes_horas_estado
    ON reportes_horas(estado_aprobacion);

CREATE INDEX idx_facturas_proyecto_id
    ON facturas(proyecto_id);
