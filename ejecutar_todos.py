import os
import sys
import subprocess

def iniciar_app():
    print("=========================================================")
    print("        CARGANDO CONFIGURACIÓN DE ALQUIMIA MÁGICA       ")
    print("=========================================================")
    print("Iniciando la interfaz gráfica de Tkinter...")
    print("Nota: Puedes cerrar la ventana o presionar Ctrl + C en la")
    print("consola para abortar o reiniciar el proceso de forma segura.")
    print("=========================================================")
    
    ruta_script = os.path.join("SCRIPTS", "interfaz.py")
    
    try:
        subprocess.run([sys.executable, ruta_script], check=True)
    except KeyboardInterrupt:
        print("\n\n[!] Ejecución interrumpida de forma segura por el usuario (Ctrl + C).")
    except Exception as e:
        print(f"\n[!] Se produjo un error durante la ejecución: {e}")

if __name__ == "__main__":
    root_dir = os.path.dirname(os.path.abspath(__file__))
    if root_dir:
        os.chdir(root_dir)
    iniciar_app()