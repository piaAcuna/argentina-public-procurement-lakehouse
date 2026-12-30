# argentina-public-procurement-lakehouse
End-to-end Lakehouse architecture analyzing public procurement and corporate registry data using Azure, Databricks, PySpark, and SQL.

# Lakehouse de Compras Públicas de Argentina 🇦🇷

Proyecto de ingeniería de datos extremo a extremo con arquitectura **Medallion (Bronce, Plata, Oro)** para ingerir, normalizar y cruzar datos de compras públicas (licitaciones, adjudicaciones, contratos y presupuestos) con registros societarios en Argentina.

## 🎯 Problema y objetivos
Los datos de compras y los registros de empresas suelen estar separados y con formatos inconsistentes. Este flujo resuelve el cruce de entidades para responder:
* ¿Qué empresas y proveedores ganan mayor volumen y monto en licitaciones?
* ¿Cuánto tardan en promedio los organismos entre apertura y adjudicación?
* ¿Cómo se reparten los contratos por rubro, provincia y red de proveedores?

## 🏗️ Arquitectura y stack
* **Ingesta:** Python / Azure Data Factory (ADF) / Pipelines de Microsoft Fabric
* **Almacenamiento:** ADLS Gen2 / OneLake y Delta Lake
* **Procesamiento y cruce:** PySpark (Databricks / Fabric)
* **Modelado:** Spark SQL (esquema estrella en capa Oro)
* **Fuentes:** Portal de Datos Abiertos de Argentina (`datos.gob.ar`, COMPR.AR y Registro Nacional de Sociedades)

### Capas Medallion
1. **Bronce (crudo):** CSV/JSON sin tocar con marca de tiempo de ingesta.
2. **Plata (limpio):** validación de dígito verificador de CUIT, normalización de textos, similitud de razones sociales y `MERGE` incremental en Delta.
3. **Oro (analítico):** modelo dimensional (`fact_awards`, `dim_suppliers`, `dim_agencies`, `dim_date`) listo para BI.

## 📂 Estructura del repositorio
```text
├── adf_pipelines/   # JSON de pipelines de ADF o Fabric
├── docs/            # Diagramas y diccionario de datos
├── notebooks/       # Notebooks de PySpark y SQL (Bronce, Plata, Oro)
├── src/             # Utilidades Python (validador de CUIT, helpers)
└── tests/           # Pruebas unitarias con pytest
```

## 🚀 Avance
- [x] Repositorio y estructura Medallion
- [x] Validador de CUIT (`src/cuit_validator.py`)
- [ ] Ingesta automática desde `datos.gob.ar` (Bronce)
- [ ] Limpieza, cruce por CUIT y Delta Lake (Plata)
- [ ] Esquema estrella (Oro)
- [ ] Tablero en Power BI


