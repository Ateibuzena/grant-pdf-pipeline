# Pipeline de Extracción y Clasificación de Subvenciones

## Contexto y Problema

Gestionamos convocatorias de subvenciones distribuidas en PDFs con formatos muy heterogéneos. El sistema actual intenta extraer información clave, clasificar cada subvención y ofrecer filtros para que las empresas encuentren ayudas relevantes — pero falla en varios puntos críticos:

- Los PDFs tienen estructuras radicalmente distintas entre sí
- Los importes aparecen en formatos diversos (`12.000€`, `50.000 euros`, `100k`)
- Las categorías no están estandarizadas ni son consistentes
- El matching entre subvenciones y perfiles de empresa no funciona de forma fiable

---

## Objetivo

Construir un **pipeline automático** que, dado un conjunto de PDFs de convocatorias, sea capaz de:

1. Extraer el texto del PDF de forma robusta
2. Limpiar y estructurar los datos en un esquema común
3. Clasificar la subvención por tipo, sector y destinatario
4. Exponer filtros que permitan a las empresas encontrar las ayudas más relevantes para su perfil

---

## Datos de Entrada

Los PDFs provienen de fuentes heterogéneas. Se han identificado al menos dos formatos habituales:

**Formato narrativo (texto libre):**
```
Programa Kit Digital
Ministerio de Economía
Ayudas hasta 12.000€ para digitalización de pymes.

Programa Innovación Tecnológica
Comunidad de Madrid
Subvenciones de hasta 50.000 euros para proyectos de I+D.

Startup Boost
Junta de Andalucía
Financiación máxima 100k para empresas tecnológicas.
```

**Formato estructurado (campos etiquetados):**
```
Ayuda: Innovación
Organismo: Junta Andalucía
Importe máximo: 50.000 €
Sector: tecnología
```

El pipeline debe manejar ambos —y los casos intermedios— sin configuración manual por cada fuente.

---

## Arquitectura del Pipeline

```
PDF(s)
  │
  ▼
[ 1. Extracción de texto ]
  │  pdfplumber / PyMuPDF / OCR fallback
  │
  ▼
[ 2. Limpieza y estructuración ]
  │  Normalización de importes, organismos, fechas
  │  Detección de formato (libre vs. etiquetado)
  │
  ▼
[ 3. Clasificación ]
  │  Sector, tipo de beneficiario, ámbito territorial
  │  Modelo LLM o reglas + embeddings
  │
  ▼
[ 4. Indexación y filtros ]
     Búsqueda por sector, importe, organismo, tipo de empresa
```

### Módulo 1 — Extracción de Texto

- Librería principal: `pdfplumber` o `PyMuPDF`
- Fallback OCR para PDFs escaneados: `pytesseract` + preprocesado con `Pillow`
- Salida: texto plano por página, con metadatos de posición si están disponibles

### Módulo 2 — Limpieza y Estructuración

Detecta el formato del documento y aplica el parser correspondiente:

| Campo | Ejemplos de entrada | Salida normalizada |
|---|---|---|
| `importe_max` | `12.000€` / `50.000 euros` / `100k` | `12000` (entero, EUR) |
| `organismo` | `Min. Economía` / `Junta Andalucía` | nombre canónico |
| `fecha_limite` | `31 de marzo de 2025` / `31/03/25` | `2025-03-31` |
| `sector` | `tecnología` / `I+D` / `digitalización` | etiqueta estándar |

### Módulo 3 — Clasificación

Cada convocatoria se etiqueta con:

- **Tipo de ayuda:** subvención directa / préstamo / bonificación / concurso
- **Beneficiario:** autónomo / pyme / startup / gran empresa / entidad pública
- **Ámbito territorial:** nacional / autonómico / europeo
- **Sector principal:** tecnología / industria / agricultura / cultura / I+D / otro

La clasificación puede implementarse con reglas + embeddings semánticos, o delegarse a un LLM con un prompt estructurado.

### Módulo 4 — Filtros y Matching

Una vez indexadas, las subvenciones se pueden consultar con filtros combinables:

```python
resultados = pipeline.buscar(
    sector="tecnología",
    tipo_empresa="pyme",
    importe_min=10000,
    ambito="nacional"
)
```

---

## Esquema de Salida (JSON)

```json
{
  "id": "kit-digital-2024",
  "nombre": "Programa Kit Digital",
  "organismo": "Ministerio de Economía",
  "importe_max": 12000,
  "moneda": "EUR",
  "descripcion": "Ayudas para digitalización de pymes.",
  "sector": ["tecnología", "digitalización"],
  "tipo_beneficiario": ["pyme"],
  "ambito": "nacional",
  "fecha_limite": null,
  "fuente_pdf": "kit_digital_2024.pdf",
  "confianza_extraccion": 0.91
}
```

---

## Stack Tecnológico Sugerido

| Componente | Herramienta |
|---|---|
| Extracción PDF | `pdfplumber`, `PyMuPDF` |
| OCR | `pytesseract` + `Pillow` |
| NLP / clasificación | `spaCy`, `sentence-transformers`, OpenAI API |
| Almacenamiento | SQLite (prototipo) / PostgreSQL (producción) |
| API / filtros | FastAPI |
| Tests | `pytest` |

---

## Estructura del Repositorio

```
grants-pipeline/
├── data/
│   ├── raw/              # PDFs originales
│   └── processed/        # JSONs estructurados
├── src/
│   ├── extractor.py      # Módulo 1: extracción de texto
│   ├── parser.py         # Módulo 2: limpieza y estructuración
│   ├── classifier.py     # Módulo 3: clasificación
│   └── search.py         # Módulo 4: filtros y matching
├── tests/
├── notebooks/            # Exploración y validación
├── requirements.txt
└── README.md
```

---

## Cómo Ejecutar el Prototipo

```bash
# Instalar dependencias
pip install -r requirements.txt

# Procesar un PDF
python src/extractor.py --input data/raw/convocatoria.pdf --output data/processed/

# Buscar subvenciones
python src/search.py --sector tecnologia --tipo_empresa pyme --importe_min 10000
```

---

## Métricas de Evaluación

Para validar la calidad del pipeline se medirá:

- **Precisión de extracción de importe:** % de PDFs donde el importe se extrae correctamente
- **F1 de clasificación de sector:** sobre un conjunto de validación anotado manualmente
- **Cobertura de campos:** % de campos obligatorios rellenos por convocatoria
- **Tiempo de procesamiento:** segundos por PDF

---

## Próximos Pasos

1. Anotar manualmente ~50 PDFs como ground truth para evaluar el pipeline
2. Implementar el parser de formato libre con LLM + validación de esquema
3. Normalizar el catálogo de organismos (tabla de aliases)
4. Diseñar la interfaz de filtros para usuarios finales
5. Evaluar integración con BDNS (Base de Datos Nacional de Subvenciones)
