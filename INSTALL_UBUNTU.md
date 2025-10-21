# Guía de Instalación en Ubuntu/Linux

Esta guía te ayudará a configurar y ejecutar la aplicación de registro de asistencia MPFN en Ubuntu o cualquier distribución Linux.

## Requisitos Previos

### 1. Actualizar el sistema

```bash
sudo apt update
sudo apt upgrade -y
```

### 2. Instalar Python 3 y pip

Ubuntu generalmente ya tiene Python 3 instalado. Verifica la versión:

```bash
python3 --version
```

Si no está instalado o necesitas actualizarlo:

```bash
sudo apt install python3 python3-pip -y
```

### 3. Instalar Google Chrome

```bash
# Descargar e instalar Google Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb

# Instalar dependencias faltantes si es necesario
sudo apt --fix-broken install -y

# Verificar instalación
google-chrome --version
```

### 4. Instalar dependencias del sistema para Selenium

```bash
sudo apt install -y \
    wget \
    unzip \
    xvfb \
    libxi6 \
    libgconf-2-4 \
    libnss3 \
    libxss1 \
    libappindicator3-1 \
    libindicator7 \
    libpango1.0-0 \
    fonts-liberation
```

## Instalación de la Aplicación

### 1. Navegar al directorio del proyecto

```bash
cd /ruta/a/assistance-mp
```

### 2. Crear un entorno virtual (recomendado)

```bash
# Instalar python3-venv si no está instalado
sudo apt install python3-venv -y

# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate
```

### 3. Instalar dependencias de Python

```bash
pip install -r requirements.txt
```

## Ejecución de la Aplicación

### Modo Normal (con interfaz gráfica)

```bash
python3 registro_asistencia.py
```

### Modo Headless (sin interfaz gráfica)

Edita el archivo `registro_asistencia.py` y descomenta la línea:

```python
chrome_options.add_argument('--headless')
```

Luego ejecuta:

```bash
python3 registro_asistencia.py
```

### Ejecución en servidor sin GUI

Si estás en un servidor sin entorno gráfico, necesitas xvfb:

```bash
# Instalar xvfb si no está instalado
sudo apt install xvfb -y

# Ejecutar con xvfb
xvfb-run python3 registro_asistencia.py
```

## Configuración de Ejecución Automática

### 1. Crear un script de ejecución

```bash
nano ~/ejecutar_registro.sh
```

Contenido del script:

```bash
#!/bin/bash
cd /ruta/a/assistance-mp
source venv/bin/activate
python3 registro_asistencia.py
```

Dale permisos de ejecución:

```bash
chmod +x ~/ejecutar_registro.sh
```

### 2. Programar con Cron (ejecución automática)

```bash
crontab -e
```

Agregar una línea para ejecutar automáticamente (ejemplo: todos los días a las 8:00 AM):

```bash
0 8 * * * /home/tu_usuario/ejecutar_registro.sh >> /home/tu_usuario/registro_log.txt 2>&1
```

## Solución de Problemas en Ubuntu

### Error: "selenium.common.exceptions.WebDriverException"

Asegúrate de tener Chrome instalado:

```bash
google-chrome --version
```

### Error: "Permission denied"

Asegura que los scripts tengan permisos de ejecución:

```bash
chmod +x registro_asistencia.py
```

### Error: "Display not found"

Si estás en un servidor sin GUI, usa xvfb o modo headless:

```bash
xvfb-run python3 registro_asistencia.py
```

O activa el modo headless en el código.

### Error: "Chrome driver not found"

El script usa `webdriver-manager` que descarga automáticamente el driver correcto. Si falla:

```bash
# Limpiar caché
rm -rf ~/.wdm

# Reinstalar webdriver-manager
pip uninstall webdriver-manager -y
pip install webdriver-manager
```

### Problemas de permisos con Chrome

```bash
sudo chmod -R 755 /opt/google/chrome
```

## Diferencias entre Windows y Ubuntu

| Aspecto | Windows | Ubuntu |
|---------|---------|--------|
| Comando Python | `python` | `python3` |
| Instalación Chrome | Descarga .exe | `apt install` o .deb |
| Entorno virtual | `venv\Scripts\activate` | `source venv/bin/activate` |
| Sin GUI | No común | Usar xvfb o headless |
| Rutas | Backslash `\` | Forward slash `/` |

## Verificación de Instalación

Ejecuta este comando para verificar que todo está instalado correctamente:

```bash
# Verificar Python
python3 --version

# Verificar pip
pip3 --version

# Verificar Chrome
google-chrome --version

# Verificar dependencias Python
pip list | grep selenium
pip list | grep webdriver-manager
```

## Notas Adicionales

1. **Firewall**: Asegúrate de que el firewall permita conexiones salientes a internet
2. **Proxy**: Si estás detrás de un proxy, configúralo en las variables de entorno
3. **Recursos**: El script consume aproximadamente 200-300 MB de RAM durante la ejecución
4. **Logs**: Considera redirigir la salida a un archivo de log para depuración

## Ejemplo Completo de Instalación

```bash
# Actualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar Python y pip
sudo apt install python3 python3-pip python3-venv -y

# Instalar Chrome
wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
sudo dpkg -i google-chrome-stable_current_amd64.deb
sudo apt --fix-broken install -y

# Clonar o navegar al proyecto
cd ~/assistance-mp

# Crear y activar entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python3 registro_asistencia.py
```

## Soporte

Si encuentras problemas específicos de Ubuntu, revisa:
- Los logs del sistema: `journalctl -xe`
- Los permisos de archivos: `ls -la`
- El estado de Chrome: `google-chrome --version`
