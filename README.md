# Sistema de Registro de Asistencia MPFN

Aplicación de Python que automatiza el registro de asistencia en el Portal del Ministerio Público - Fiscalía de la Nación.

## Descripción

Este script utiliza Selenium para automatizar el proceso de registro de asistencia en el portal web del MPFN, navegando automáticamente a la página de marcación, ingresando el DNI y completando el registro.

## Compatibilidad

✅ **Windows 10/11**
✅ **Ubuntu/Linux**
✅ **macOS**

El script detecta automáticamente el sistema operativo y se adapta en consecuencia.

## Requisitos Previos

- Python 3.8 o superior
- Google Chrome instalado
- ChromeDriver (se gestiona automáticamente con webdriver-manager)

## Instalación

### En Windows

1. Clona o descarga este repositorio

2. Instala las dependencias necesarias:
```bash
pip install -r requirements.txt
```

### En Ubuntu/Linux

📖 **Ver guía detallada**: [INSTALL_UBUNTU.md](INSTALL_UBUNTU.md)

Instalación rápida:
```bash
# Instalar Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt --fix-broken install -y

# Instalar dependencias Python
pip3 install -r requirements.txt
```

## Uso

### Ejecución Básica

El script registra automáticamente tres DNIs configurados por defecto:
- 76920918
- 76754287
- 71995612

**Windows:**
```bash
python registro_asistencia.py
```

**Ubuntu/Linux:**
```bash
python3 registro_asistencia.py
```

El script abrirá el navegador una sola vez, registrará los tres DNIs de forma secuencial y luego cerrará el navegador automáticamente.

### Modificar los DNIs

Para cambiar los DNIs a registrar, edita la lista `lista_dnis` en la función `main()` del archivo `registro_asistencia.py:193`:

```python
def main():
    # Lista de DNIs a registrar
    lista_dnis = [
        "76920918",
        "76754287",
        "71995612"
    ]
    ...
```

Puedes agregar o quitar DNIs de la lista según necesites:

```python
# Ejemplo: Agregar más DNIs
lista_dnis = [
    "12345678",
    "87654321",
    "11223344",
    "99887766"
]
```

### Modo Headless (Sin Interfaz Gráfica)

Si deseas ejecutar el script sin abrir el navegador visible, descomenta la siguiente línea en el archivo:

```python
chrome_options.add_argument('--headless')
```

## Estructura del Proyecto

```
assistance-mp/
├── registro_asistencia.py    # Script principal de automatización
├── requirements.txt           # Dependencias del proyecto
├── README.md                  # Este archivo
└── INSTALL_UBUNTU.md          # Guía de instalación para Ubuntu/Linux
```

## Funcionamiento

El script realiza las siguientes acciones:

1. Abre el navegador Chrome **una sola vez**
2. Navega a: https://portal.mpfn.gob.pe/voluntariado/#/libre-asistencia/marcacion
3. Espera a que la página cargue completamente
4. **Para cada DNI en la lista**:
   - Localiza el campo de DNI
   - Ingresa el DNI
   - Hace click en el botón "Registrar"
   - Espera la confirmación del registro
   - Continúa con el siguiente DNI
5. Muestra un **resumen completo** de todos los registros
6. Cierra automáticamente el navegador

### Ejemplo de Salida

```
============================================================
SISTEMA DE REGISTRO DE ASISTENCIA - MPFN
============================================================
Total de personas a registrar: 3

DNIs a procesar:
  1. DNI: 76920918
  2. DNI: 76754287
  3. DNI: 71995612
============================================================

[1/3] Procesando...
==================================================
Registrando DNI: 76920918
==================================================
✓ DNI 76920918 ingresado correctamente
✓ ¡Registro exitoso para DNI 76920918!

[2/3] Procesando...
==================================================
Registrando DNI: 76754287
==================================================
✓ DNI 76754287 ingresado correctamente
✓ ¡Registro exitoso para DNI 76754287!

[3/3] Procesando...
==================================================
Registrando DNI: 71995612
==================================================
✓ DNI 71995612 ingresado correctamente
✓ ¡Registro exitoso para DNI 71995612!

============================================================
RESUMEN DE REGISTROS
============================================================
Total de DNIs procesados: 3
✓ Registros exitosos: 3
  - DNI: 76920918
  - DNI: 76754287
  - DNI: 71995612
```

## Características

- **Registro múltiple**: Registra varios DNIs en una sola ejecución
- **Una sola sesión**: Abre el navegador una vez y registra todos los DNIs
- **Resumen detallado**: Muestra estadísticas de registros exitosos y fallidos
- **Multiplataforma**: Funciona en Windows, Ubuntu/Linux y macOS
- **Detección automática de SO**: Se adapta automáticamente al sistema operativo
- **Gestión automática de drivers**: No necesitas descargar ChromeDriver manualmente
- Manejo robusto de errores por cada DNI
- Múltiples estrategias para localizar elementos
- Esperas explícitas para asegurar la carga de elementos
- Mensajes informativos detallados durante la ejecución
- Cierre automático del navegador al finalizar
- **Compatible con servidores**: Puede ejecutarse en modo headless o con xvfb
- **Indicadores visuales**: Usa símbolos ✓ y ✗ para mostrar el estado de cada registro

## Solución de Problemas

### Error: ChromeDriver no encontrado

Asegúrate de tener Chrome instalado. El script intentará gestionar ChromeDriver automáticamente.

### Error: No se encuentra el elemento

La página puede haber cambiado su estructura. Revisa los selectores en el código o contacta al desarrollador.

### La página no carga

Verifica tu conexión a internet y que el portal esté disponible.

## Notas Importantes

- El script está configurado para registrar 3 DNIs por defecto: 76920918, 76754287 y 71995612
- Puedes agregar o quitar DNIs fácilmente editando la lista en `main()`
- El navegador se abre **una sola vez** para todos los registros (más eficiente)
- Asegúrate de tener permisos para acceder al portal
- El navegador se cierra automáticamente después de registrar todos los DNIs
- Los tiempos de espera están configurados para una conexión estándar
- Si un DNI falla, el script continúa con los siguientes DNIs

## Personalización

Puedes modificar los siguientes parámetros en el código:

- **Lista de DNIs**: Edita `lista_dnis` en la función `main()` (`registro_asistencia.py:193`)
- **Tiempos de espera**: Ajusta `WebDriverWait(driver, 15)` si tu conexión es lenta
- **Tiempo entre registros**: Modifica `time.sleep(2)` en la línea 158 para ajustar la pausa entre DNIs
- **Opciones del navegador**: Agrega más opciones en `chrome_options`

## Licencia

Este proyecto es de código abierto y está disponible para uso personal.

## Autor

Creado para automatizar el registro de asistencia en el Portal MPFN
