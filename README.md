pedido_pendiente_dashboard/
│
├── app.py                          # Punto de entrada de Streamlit
├── config.py                       # Configuración general
├── requirements.txt                # Dependencias
├── README.md                       # Documentación
│
├── assets/
│   ├── logo.png
│   └── styles.css                  # (Opcional)
│
├── data/
│   └── ejemplo.xlsx                # (Opcional)
│
└── src/
    │
    ├── data/
    │   ├── loader.py               # Lectura del Excel
    │   ├── validator.py            # Validación de columnas y datos
    │   └── transform.py            # Limpieza y transformación
    │
    ├── services/
    │   └── analytics.py            # Todos los cálculos y KPIs
    │
    ├── dashboard/
    │   ├── sidebar.py              # Barra lateral
    │   ├── filters.py              # Aplicación de filtros
    │   └── cards.py                # Tarjetas KPI
    │
    ├── charts/
    │   ├── materiales.py           # Gráficos por material
    │   ├── clientes.py             # Gráficos por cliente
    │   ├── pedidos.py              # Gráficos por OV
    │   ├── fechas.py               # Gráficos por fecha de entrega
    │   └── pareto.py               # Pareto de clientes/materiales
    │
    ├── pages/
    │   ├── resumen.py              # Dashboard principal
    │   ├── materiales.py           # Análisis por material
    │   ├── clientes.py             # Análisis por cliente
    │   ├── pedidos.py              # Análisis por OV
    │   ├── fechas.py               # Análisis por fechas
    │   └── simulador.py            # Simulación de recuperación
    │
    ├── reports/
    │   └── excel.py                # Exportación a Excel
    │
    └── utils/
        ├── constants.py            # Constantes y nombres de columnas
        ├── formatters.py           # Formatos (kg, toneladas, fechas)
        └── helpers.py              # Funciones auxiliares