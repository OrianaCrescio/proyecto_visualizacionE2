# Proyecto Visualizacion

Proyecto grupal IIC2026 — Visualización de Información · Entrega 2: la visualización pasa al mundo físico (sala de cartón con LED, lector ArUco y sonido).
Integrantes: Antonia Ramos · Oriana Crescio · Florencia Godoy

**Acceso:**
Para acceder a la visualización en la web: https://orianacrescio.github.io/proyecto_visualizacionE2/

**Documento de entrega:** [`docs/entrega.md`](docs/entrega.md)

**Video final (V4):** https://youtu.be/y-Pe2T_EVhU · los videos de las cuatro versiones están en [`docs/evidencia/V4/README.md`](docs/evidencia/V4/README.md)

**Tema:**
Matrícula en Educación Superior en Chile por sexo, carrera y área del conocimiento (2007-2026)

**Descripción del dataset:**
Microdatos anonimizados (un registro por estudiante matriculado por año) de la matrícula en educación superior en Chile, serie 2007-2026. Incluye sexo, carrera, área del conocimiento (y clasificación internacional CINE-13), institución, tipo de institución, región, nivel (pregrado/posgrado) y modalidad.
Entre 0,8 y 1,5 millones de registros por año. Fuente: Centro de Estudios MINEDUC, publicado en datosabiertos.mineduc.cl.
Se complementa con la serie de matrícula por sexo y región 1984–2025.

**Idea de la historia que desean presentar:**
Queremos mostrar no solo que las mujeres ya son mayoría en la matrícula de educación superior en Chile, sino que esa "igualdad" en el número total esconde una fuerte segregación por área: mientras la salud y la educación se feminizan cada año más, la tecnología y las ingenierías siguen dominadas por hombres, con una brecha que apenas se mueve desde 2007. Buscamos comunicar esto a estudiantes de enseñanza media en proceso de elegir carrera, y a quienes diseñan políticas de fomento a mujeres en STEM.

## Estructura

```
index.html                         redirige a pagina/ (GitHub Pages publica la raíz)
README.md

pagina/                            ← TODO lo que carga la página web
├── index.html
├── css/style.css
├── js/
│   ├── regiones.js                vista por regiones (dot plot, slider/play, tooltip)
│   ├── carreras.js                vista por áreas y carreras (hombres | mujeres, 2007 vs. año)
│   └── sonido.js                  sonificación (Web Audio API)
└── data/                          datos livianos que usa la página (los generan los scripts)
    ├── matricula_genero_region.csv
    ├── carreras_pregrado.csv
    └── regiones.geojson           mapa de las 16 regiones

servidor.py                        servidor local: sincroniza el teléfono y detecta los ArUco
arduino/                           sketches (SalaLEDs es el de la sala; Infovis, el de la balanza de V1)
tests/                             pruebas del servidor y del detector ArUco

docs/                              ← documentos del proyecto
├── entrega.md                     documento de entrega (V1→R1→V2→R2→V3→R3→V4)
├── metodologia.md                 cómo iteramos: ramas, commits, tags, checklists
├── investigacion.md               fuentes, variables y hallazgos en los datos
├── evaluacion_usuarios/           hoja del observador (thinking aloud), una por ronda
└── evidencia/V1 … V4/             por versión: capturas, video y pagina/ (copia navegable)
                                   ej. evidencia/V1/pagina/ = V1 revisada en la R1 (commit 0ba61f3)

procesamiento/                     ← de dónde salen los datos de pagina/data/ (la web no lo usa)
├── originales/                    País.csv, Región.csv (+ geo-chile/ y microdatos: no se suben)
├── intermedios/                   matricula_carrera.csv (microdatos 2007–2026 agregados)
└── scripts/
    ├── procesar_regiones.py       Región.csv → pagina/data/matricula_genero_region.csv
    ├── procesar_carreras.py       .rar del MINEDUC → intermedios/matricula_carrera.csv
    ├── resumir_carreras.py        matricula_carrera.csv → pagina/data/carreras_pregrado.csv
    └── generar_mapa_regiones.py   geo-chile/ (comunas) → pagina/data/regiones.geojson
```

## Cómo correrlo

```bash
# Vista local y control manual, sin usar la cámara (desde la raíz del proyecto)
python3 servidor.py
# Abrir en la computadora: http://localhost:8000/pagina/
```

Para habilitar el lector ArUco desde el teléfono, instala `mkcert` con el gestor de
tu sistema, detén el servidor HTTP anterior y prepara HTTPS local:

```bash
python3 -m pip install -r requirements-servidor.txt
mkcert -install
mkdir -p certificados-locales
IP_LAN=$(python3 -c 'import servidor; print(servidor.ip_local())')
mkcert -cert-file certificados-locales/local-cert.pem \
  -key-file certificados-locales/local-key.pem \
  localhost 127.0.0.1 ::1 "$IP_LAN"
python3 servidor.py --cert certificados-locales/local-cert.pem \
  --key certificados-locales/local-key.pem
```

Abre en el teléfono la URL HTTPS de la red que imprime el servidor. Para confiar en
el certificado, consulta la ruta que imprime `mkcert -CAROOT`, copia **solo**
`rootCA.pem` al teléfono e instálalo como certificado de CA de confianza (en iOS
también hay que habilitar la confianza completa). Nunca copies `rootCA-key.pem`.
Los certificados locales no se versionan y quedan en `certificados-locales/`.

### Ejecutar desde Windows con el proyecto en WSL2

Abre PowerShell de Windows (no la terminal Linux). Instala una vez:

```powershell
winget install --id Python.Python.3.13 --exact --source winget
winget install --id FiloSottile.mkcert --exact --source winget
```

Reabre PowerShell, ajusta `$project` a la ruta de tu distribución y usuario Linux
(`\\wsl.localhost\<distro>\home\<usuario>\proyecto_visualizacionE2`), y prepara el
entorno Windows. El entorno virtual y los certificados quedan fuera del repositorio:

```powershell
$project = '\\wsl.localhost\Ubuntu\home\TU_USUARIO_LINUX\proyecto_visualizacionE2'
Set-Location $project
$python = "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe"
$venv = "$env:LOCALAPPDATA\proyecto_visualizacionE2\venv"
& $python -m venv $venv
& "$venv\Scripts\python.exe" -m pip install -r (Join-Path $project 'requirements-servidor.txt')
& "$venv\Scripts\python.exe" -m unittest discover -s tests -v
mkcert -install
$ip = (Get-NetIPConfiguration | Where-Object { $_.IPv4DefaultGateway } | Select-Object -First 1).IPv4Address.IPAddress
$certDir = "$env:LOCALAPPDATA\proyecto_visualizacionE2\certs"
New-Item -ItemType Directory -Force $certDir | Out-Null
mkcert -cert-file "$certDir\local-cert.pem" -key-file "$certDir\local-key.pem" localhost 127.0.0.1 $ip
& "$venv\Scripts\python.exe" .\servidor.py --cert "$certDir\local-cert.pem" --key "$certDir\local-key.pem"
```

Si el teléfono no alcanza el servidor, ejecuta PowerShell **como administrador** y
permite el puerto solo en redes privadas y la subred local:

```powershell
New-NetFirewallRule -DisplayName 'Proyecto VisualizacionE2 HTTPS local' -Direction Inbound -Action Allow -Protocol TCP -LocalPort 8000 -Profile Private -RemoteAddress LocalSubnet
```

`mkcert -install` confía la CA en Windows. Para el teléfono, copia únicamente
`rootCA.pem` desde la carpeta que devuelve `mkcert -CAROOT` e instálalo como CA de
confianza; nunca copies `rootCA-key.pem`.

## Probar el lector ArUco

1. Instala el detector y ejecuta las pruebas de los cinco IDs:

   ```bash
   python3 -m pip install -r requirements-servidor.txt
   python3 -m unittest discover -s tests -v
   ```

2. Inicia el servidor con HTTPS como se indica arriba. Abre en la computadora
   `https://localhost:8000/pagina/` y conecta el Arduino desde esa pantalla.
3. Conecta el teléfono a la misma Wi‑Fi, escanea el QR de la pantalla y concede
   permiso de cámara. Enfoca un ArUco, retíralo y enfoca otro; la carrera debe cambiar
   en la visualización y en las luces.

El lector detecta marcadores `DICT_4X4_1000` IDs 0–4. Los cuadros de cámara se envían
por HTTPS al servidor local y se procesan en memoria; no se guardan. La pantalla
principal sigue permitiendo elegir manualmente regiones, áreas y carreras.
Asignaciones: ID 0, Ingeniería en Electricidad; ID 1, Ingeniería en Prevención de
Riesgos; ID 2, Obstetricia y Puericultura; ID 3, Filosofía; ID 4, Pedagogía en
Educación de Párvulos. Para agregar más, actualiza el mapa de IDs en
`pagina/js/lector-arucos.js`.

El servidor y su API no tienen autenticación: úsalos solo en una red Wi‑Fi de
confianza y no los expongas a Internet. Mantén la terminal abierta y permite
conexiones locales al puerto 8000 si el firewall pregunta.

## Regenerar datos

```bash
python3 procesamiento/scripts/procesar_regiones.py
pip install pandas unrar-cffi
python3 procesamiento/scripts/procesar_carreras.py "ruta/a/sin descomprimir.zip"
python3 procesamiento/scripts/resumir_carreras.py
pip install shapely
python3 procesamiento/scripts/generar_mapa_regiones.py
```

El QR y el control remoto requieren este servidor local; la versión estática de
GitHub Pages sigue disponible para navegar, pero no sincroniza selecciones entre
dispositivos.

Los microdatos originales (~500 MB por año) y el GeoJSON por comuna no se suben al repositorio; solo
los archivos agregados de `procesamiento/intermedios/` y `pagina/data/`.

## Evaluación con usuarios

La hoja del observador de la Entrega 2 está en [`docs/evaluacion_usuarios/ronda_1.md`](docs/evaluacion_usuarios/ronda_1.md)
y su resumen en la sección 10 de [`docs/entrega.md`](docs/entrega.md).
