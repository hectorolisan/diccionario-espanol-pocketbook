# Diccionario completo de español para PocketBook (`.dic` / SDIC)

Diccionario monolingüe de español en formato nativo de **PocketBook** (`Espanol_Wikcionario_2026.dic`), diseñado para sustituir al Wikcionario de fábrica del lector.

- **2.187.542 entradas** (131.447 lemas, 5.199 remisiones resueltas, 979.627 formas flexionadas y más de 1,1 millones de derivadas y verbos con pronombres enclíticos).
- **100 % en español** (0 definiciones en inglés, 0 fichas vacías).
- **Sin definiciones circulares:** más de medio millón de entradas derivadas (*desdeñosa* → «Que manifiesta desdén», *ignominioso*, *estrepitoso*, *vituperable*, *basáltico*, *insoslayable*…) incluyen justo debajo la definición breve de la palabra raíz (con salto doble si hace falta).
- **28.615 locuciones, expresiones y refranes** indexados tanto por frase completa como en cada palabra clave.
- **Sinónimos, antónimos, palabras afines, ejemplos y etimologías** en un archivo compacto de **52,0 MB**.

![Portada de Diccionario Español PocketBook](public/cover.webp)

## Descarga directa

Descarga el archivo listo para usar desde la última publicación en Releases:

👉 **[Descargar `Espanol_Wikcionario_2026.dic` (52,0 MB)](https://github.com/AndreaVazquez/diccionario-espanol-pocketbook/releases/latest/download/Espanol_Wikcionario_2026.dic)**

(O visita la página de [Releases](https://github.com/AndreaVazquez/diccionario-espanol-pocketbook/releases) para ver las notas de la versión.)

## Instalación en PocketBook

Funciona en lectores PocketBook (Verse, Era, InkPad, Touch Lux, etc.):

1. Conecta el PocketBook al ordenador por cable USB.
2. Copia `Espanol_Wikcionario_2026.dic` dentro de la carpeta **`system/dictionaries/`** del lector.
   > *En macOS o Linux la carpeta `system` puede aparecer oculta; en Finder pulsa `⌘ + Shift + .` para mostrar carpetas ocultas.*
3. Expulsa el dispositivo de forma segura y **reinicia** el PocketBook.
4. Al abrir un libro y pulsar sobre una palabra, toca el selector de diccionario y elige **`Español (Wikcionario 2026)`** (también puedes dejarlo por defecto en *Ajustes → Idioma → Diccionarios*).

## Qué mejora respecto al diccionario de fábrica

- **Sin definiciones inútiles de flexión:** nunca muestra «forma del femenino plural de…», «tercera persona del…», «participio de…» ni tablas rotas. Tocar *vilipendiada*, *zafios* o *menoscababa* muestra directamente la definición de *vilipendiar*, *zafio* y *menoscabar*.
- **Sin callejones circulares:** cuando una definición remite a su raíz o a un sinónimo culto (*desdeñoso* → «Que manifiesta desdén», *vituperable* → «Que puede o debe ser vituperado», *insoslayable* → «Que no se puede soslayar», *basáltico* → «Perteneciente o relativo al basalto»), muestra justo debajo la definición breve de esa raíz (siguiendo hasta dos saltos si la raíz también era derivativa, y sin saturar palabras cotidianas como *agua* o *casa*).
- **Remisiones y verbos pronominales resueltos:** «Variante / grafía / forma pronominal de X» (*remplazado* → *remplazar*, variante de *reemplazar*; *desasosegarse* → *desasosegar*) muestra directamente el significado de X.
- **Orden inteligente por uso:** cuando una palabra es lema y forma a la vez (*casas*, *tristes*, *desdén*, *clavo*), aparece primero el significado más usado.
- **Tildes y eñe:** las palabras que el buscador del lector agrupa bajo la misma clave (*más*/*mas*, *año*/*ano*) comparten ficha bien separada.
- **Páginas vacías del Wikcionario completadas al 100 %:** miles de palabras cotidianas y cultas que en el Wikcionario español se quedaron sin definición al borrarse textos antiguos (*sonreír*, *retroceder*, *casualidad*, *divorciar*, *arramplar*, *malmeter*, *cromatografía*…) llevan ahora definición completa en español, con etiquetas de uso y ejemplos.
- **Locuciones, expresiones y refranes (28.615):** cada palabra lista sus expresiones con significado (*clavo* → «dar en el clavo», *tripas* → «hacer de tripas corazón»), las palabras que solo viven en locuciones tienen ficha (*bocajarro*, *mansalva*) y cualquier locución o refrán puede consultarse completo (*a carta cabal*, *armarse la marimorena*, *a Dios rogando, y con el mazo dando*).
- **Locuciones latinas y extranjerismos cultos:** incluye más de 220 expresiones frecuentes en narrativa y ensayo (*status quo*, *ad hoc*, *de facto*, *de jure*, *deus ex machina*, *mutatis mutandis*, *tábula rasa*, *amor fati*, *faux pas*, *savoir faire*, *sotto voce*, *zeitgeist*, *schadenfreude*, *doppelgänger*, *tsundoku*…).
- **Sinónimos y antónimos enriquecidos:** combina los del Wikcionario español (por acepción) con relaciones inversas, Wikcionario inglés y WordNet español (filtrados por categoría y confirmación cruzada).
- **Derivadas y verbos con enclíticos:** cubre adverbios en `-mente` (mostrando también el adjetivo base: *abyectamente* → *abyecto*, *ineluctablemente* → *ineluctable*), verbos con pronombres pegados —incluidas formas literarias clásicas— (*menoscabándolo*, *decírselo*, *siéntate*, *díjole*, *volviose*, *hallábase*), superlativos (*guapísima*), diminutivos (*hermanita*, *pececito* → *pez*), aumentativos/despectivos (*bocaza*, *escritorzuelo*, *empleaducho*), adjetivos en `-nte` (*deprimente* → *deprimir*) y prefijos productivos (*autosabotaje*, *sobrecompensar*).

## Ejemplos reales de consulta

```text
desdeñosa → desdeñoso
desdeñoso · adjetivo
1. Que manifiesta desdén.
  → desdén: Frialdad u hostilidad en el trato que reflejan la poca estima que se tiene por alguien.
Sinónimos: displicente
```

```text
vilipendiada → vilipendiar
vilipendiar · verbo transitivo
1. Tratar con vilipendio a una persona o despreciar algo.
  Sinónimos: menospreciar, denigrar, agraviar, denostar, infamar
Más sinónimos: blasfemar, injuriar, satanizar
```

```text
abyectamente · adverbio
1. De manera abyecta, vil o despreciable.

abyectamente → abyecto (adverbio: de manera abyecta)
abyecto · adjetivo
1. Digno de desprecio.
  Sinónimos: despreciable, vil, sórdido, ruin
```

```text
remplazado → remplazar, variante de reemplazar
reemplazar · verbo transitivo
1. Poner una cosa o persona en lugar de otra.
  Sinónimos: sustituir
```

```text
armarse la marimorena · locución verbal
1. Armarse un gran alboroto, escándalo o riña.
```

## Regenerar o consultar desde el código fuente

### Requisitos

- Python 3.10 o superior
- pip (gestor de paquetes de Python)
- Unos 2 GB de disco y 6 GB de memoria libre para generar el diccionario completo

### Preparación

1. Clona el repositorio o descarga los archivos del proyecto.

```bash
git clone git@github.com:hectorOliSan/diccionario-espanol-pocketbook.git
```

2. Crea un entorno virtual:

```bash
python -m venv .venv
```

3. Activa el entorno virtual:

```bash
source .venv/bin/activate     # Linux/macOS
.venv\Scripts\activate        # Windows
```

4. Instala las dependencias:

```bash
pip install -r requirements.txt
```

### Uso

```bash
# Descargar las fuentes que falten y generar output/Espanol_Wikcionario_2026.dic (~2-5 min)
python main.py build [carpeta_fuentes]

# Consultar palabras o locuciones
python main.py find [archivo.dic] vilipendiada sonreír "a carta cabal" zeitgeist

# Volcar el diccionario a TSV
python main.py dump [archivo.dic] salida.tsv
```

- `[carpeta_fuentes]`: carpeta de las fuentes descargadas (por defecto, `sources/`).
- `[archivo.dic]`: diccionario que se consulta o vuelca (por defecto, el generado en `output/`).

### Estructura del proyecto

```
diccionario-espanol-pocketbook/
├── .github/workflows/
│   └── release.yml                # Build y release mensual
├── data/
│   ├── lang_es_v2/                # Metadatos, tabla de plegado, morfemas y teclado del formato SDIC
│   ├── definiciones_es.tsv        # 56.675 definiciones de palabras, locuciones y refranes sin definición en el Wikcionario español
│   ├── definiciones_vacias_es.tsv # 1.907 definiciones de páginas vacías sin entrada inglesa
│   ├── refranes_es.tsv            # 388 explicaciones de refranes citados sin significado
│   └── suplemento.tsv             # 164 fichas y variantes de locuciones latinas y extranjerismos cultos
├── sources/                       # Fuentes descargadas (se crea al generar)
├── output/                        # Diccionario generado (se crea al generar)
├── public/
│   └── cover.webp
├── src/
│   ├── build_dic.py               # Genera las fichas a partir de las fuentes y los TSV
│   ├── download.py                # Descarga las fuentes
│   └── sdic.py                    # Lee y escribe el formato binario SDIC de PocketBook
├── main.py                        # Punto de entrada: build, find y dump
├── decorators.py                  # Manejo de errores y mensajes con estilo
├── requirements.txt               # Dependencias
├── .gitignore
├── LICENSE
└── README.md
```

### Release automática

El día 1 de cada mes, GitHub Actions descarga las fuentes, genera el diccionario y lo compara con el de la última release. Si ha cambiado, publica una nueva (`vAAAA.MM.DD`); si es idéntico, no publica nada. La build es reproducible: las mismas fuentes y el mismo código dan siempre el mismo archivo.

También se puede lanzar a mano, con o sin publicar:

```bash
gh workflow run release.yml -f publish=false
```

### Dependencias

- `rich`: colores y estilos en la terminal

## Fuentes y licencia

- **Datos del diccionario (`data/`, `.dic`):** licencia **[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)**, a partir de:
  - [Wikcionario](https://es.wiktionary.org/) en español e inglés vía [kaikki.org](https://kaikki.org/) (CC BY-SA 4.0).
  - WordNet español del [MCR / omw-data](https://github.com/omwn/omw-data) (CC BY 3.0).
  - [WordNet 3.0](https://wordnet.princeton.edu/) de la Universidad de Princeton.
  - Listas de frecuencia de [FrequencyWords](https://github.com/hermitdave/FrequencyWords) (CC BY-SA 4.0).
- **Código (`main.py`, `decorators.py`, `src/`):** licencia **MIT** (ver [LICENSE](LICENSE)).
