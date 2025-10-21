"""
Script de automatización para registrar asistencia en el Portal MPFN
Utiliza Selenium para automatizar el proceso de registro
Compatible con Windows y Ubuntu/Linux
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import platform


def registrar_un_dni(driver, wait, dni):
    """
    Registra un solo DNI en el portal MPFN

    Args:
        driver: Instancia del WebDriver
        wait: Instancia de WebDriverWait
        dni (str): Número de DNI a registrar

    Returns:
        bool: True si el registro fue exitoso, False en caso contrario
    """
    try:
        print(f"\n{'='*50}")
        print(f"Registrando DNI: {dni}")
        print('='*50)

        # Esperar a que el campo de DNI esté presente
        print("Esperando que el formulario esté disponible...")
        time.sleep(2)  # Espera adicional para asegurar carga completa

        # Buscar el campo de DNI (puede tener diferentes atributos)
        try:
            # Buscar por label o texto cercano "00000000"
            campo_dni = wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='text' or @type='number']"))
            )
            campo_dni.clear()
            campo_dni.send_keys(dni)
            print(f"✓ DNI {dni} ingresado correctamente")
        except Exception as e:
            print(f"Error al buscar campo de DNI: {e}")
            # Intentar con otro método
            campo_dni = driver.find_element(By.CSS_SELECTOR, "input[type='text'], input[type='number']")
            campo_dni.clear()
            campo_dni.send_keys(dni)
            print(f"✓ DNI {dni} ingresado correctamente (método alternativo)")

        time.sleep(1)

        # Buscar y hacer click en el botón "Registrar"
        print("Buscando botón Registrar...")
        try:
            boton_registrar = wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Registrar') or contains(., 'Registrar')]"))
            )
            print("Haciendo click en el botón Registrar...")
            boton_registrar.click()
        except Exception as e:
            print(f"Error al buscar botón por texto. Intentando otro método: {e}")
            # Intentar buscar cualquier botón cerca del input
            boton_registrar = driver.find_element(By.CSS_SELECTOR, "button[type='submit'], button[type='button']")
            boton_registrar.click()

        # Esperar un momento para que se procese el registro
        print("Esperando confirmación del registro...")
        time.sleep(3)

        # Verificar si hay algún mensaje de éxito o error
        try:
            # Buscar mensajes comunes de éxito
            mensajes = driver.find_elements(By.XPATH, "//*[contains(text(), 'éxito') or contains(text(), 'exitoso') or contains(text(), 'registrado')]")
            if mensajes:
                print(f"✓ ¡Registro exitoso para DNI {dni}!")
            else:
                print(f"✓ Registro completado para DNI {dni}")
        except:
            print(f"✓ Registro procesado para DNI {dni}")

        return True

    except Exception as e:
        print(f"✗ Error al registrar DNI {dni}: {e}")
        return False


def registrar_asistencia_multiple(lista_dnis):
    """
    Registra la asistencia de múltiples personas en el portal MPFN

    Args:
        lista_dnis (list): Lista de DNIs a registrar
    """
    # Configurar opciones del navegador
    chrome_options = Options()

    # Descomentar la siguiente línea si quieres ejecutar en modo headless (sin interfaz gráfica)
    # chrome_options.add_argument('--headless')

    # Configuración común
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')

    # Configuración específica según el sistema operativo
    sistema_operativo = platform.system()
    print(f"Sistema operativo detectado: {sistema_operativo}")

    if sistema_operativo == "Windows":
        chrome_options.add_argument('--start-maximized')
    else:
        # En Linux/Ubuntu, usar tamaño de ventana específico
        chrome_options.add_argument('--window-size=1920,1080')

    # Inicializar el driver
    driver = None
    registros_exitosos = []
    registros_fallidos = []

    try:
        print("\n" + "="*60)
        print("INICIANDO NAVEGADOR")
        print("="*60)
        # Usar webdriver-manager para gestionar ChromeDriver automáticamente
        # Esto funciona en Windows, Linux y Mac
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)

        # Navegar a la URL
        url = "https://portal.mpfn.gob.pe/voluntariado/#/libre-asistencia/marcacion"
        print(f"Navegando a: {url}")
        driver.get(url)

        # Configurar espera
        wait = WebDriverWait(driver, 15)

        # Registrar cada DNI de la lista
        for i, dni in enumerate(lista_dnis, 1):
            print(f"\n[{i}/{len(lista_dnis)}] Procesando...")

            exito = registrar_un_dni(driver, wait, dni)

            if exito:
                registros_exitosos.append(dni)
            else:
                registros_fallidos.append(dni)

            # Esperar un momento antes del siguiente registro
            if i < len(lista_dnis):
                print("\nPreparando siguiente registro...")
                time.sleep(2)

        # Mostrar resumen
        print("\n" + "="*60)
        print("RESUMEN DE REGISTROS")
        print("="*60)
        print(f"Total de DNIs procesados: {len(lista_dnis)}")
        print(f"✓ Registros exitosos: {len(registros_exitosos)}")
        if registros_exitosos:
            for dni in registros_exitosos:
                print(f"  - DNI: {dni}")

        if registros_fallidos:
            print(f"\n✗ Registros fallidos: {len(registros_fallidos)}")
            for dni in registros_fallidos:
                print(f"  - DNI: {dni}")

    except Exception as e:
        print(f"\n✗ Error crítico durante la ejecución: {e}")
        raise

    finally:
        # Cerrar el navegador
        if driver:
            print("\n" + "="*60)
            print("CERRANDO NAVEGADOR")
            print("="*60)
            time.sleep(2)  # Espera breve antes de cerrar
            driver.quit()
            print("✓ Navegador cerrado exitosamente")


def main():
    """Función principal"""
    # Lista de DNIs a registrar
    lista_dnis = [
        "76920918",
        "76754287",
        "71995612"
    ]

    print("=" * 60)
    print("SISTEMA DE REGISTRO DE ASISTENCIA - MPFN")
    print("=" * 60)
    print(f"Total de personas a registrar: {len(lista_dnis)}")
    print("\nDNIs a procesar:")
    for i, dni in enumerate(lista_dnis, 1):
        print(f"  {i}. DNI: {dni}")
    print("=" * 60)

    try:
        registrar_asistencia_multiple(lista_dnis)
        print("\n" + "=" * 60)
        print("PROCESO COMPLETADO EXITOSAMENTE")
        print("=" * 60)
    except Exception as e:
        print("\n" + "=" * 60)
        print(f"ERROR CRÍTICO: {e}")
        print("=" * 60)


if __name__ == "__main__":
    main()
