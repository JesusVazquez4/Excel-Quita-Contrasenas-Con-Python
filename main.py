import tkinter as tk
from tkinter import filedialog, messagebox
import re, os, zipfile, shutil, tempfile
from pathlib import Path

def seleccionar_excel():
    ruta_temp = tempfile.mkdtemp(prefix="excel_")
    ruta = filedialog.askopenfilename(filetypes=[("Archivos Excel", "*.xlsx")])
    if ruta:
        try:
            with zipfile.ZipFile(ruta, 'r') as archivo_zip:
                archivo_zip.extractall(ruta_temp)
            print("Archivos extraídos con exito.")

            xl_path = os.path.join(ruta_temp, 'xl', 'worksheets')

            for hoja in os.listdir(xl_path):
                archivo_xml = os.path.join(xl_path, hoja)
                with open(archivo_xml, 'r', encoding='utf-8') as archivo:
                    contenido = archivo.read()

                inicio, fin = '<sheetProtection', '/>'

                nuevo_contenido = re.sub(f'{inicio}.*?{fin}', '', contenido, flags=re.DOTALL)

                with open(archivo_xml, 'w', encoding='utf-8') as n_archivo:
                    n_archivo.write(nuevo_contenido)
            
            os.makedirs(Path.home()/"Documents"/"Desbloqueados", exist_ok=True)
            salida = Path.home()/"Documents"/"Desbloqueados"/"modificado.xlsx"
            with zipfile.ZipFile(salida, 'w', zipfile.ZIP_DEFLATED) as zip_ref:
                for root, dirs, files in os.walk(ruta_temp):
                    for file in files:
                        ruta_completa = os.path.join(root, file)
                        ruta_relativa = os.path.relpath(ruta_completa, ruta_temp)
                        zip_ref.write(ruta_completa, ruta_relativa)

            print("Archivo modificado con exito.")
            shutil.rmtree(ruta_temp, ignore_errors=True)
            messagebox.showinfo("Exito", "El archivo ha sido modificado con exito.")
        except Exception as e:
            print(f"Error al modificar el archivo: {e}")
            shutil.rmtree(ruta_temp, ignore_errors=True)
            messagebox.showerror("Error", f"Error al modificar el archivo: {e}")
        finally:
            ventana.destroy()

ventana = tk.Tk()
ventana.title("Desbloquear hojas de Excel")
ventana.geometry("400x80")
ventana.config(bg="#000000", background="#0C7308", borderwidth=5, border=5, relief="groove")
btn2 = tk.Button(ventana, text="Seleccionar Excel", command=seleccionar_excel)
btn2.config(background="#FFFFFF", relief="solid", borderwidth=2, border=2, font=("Arial", 12, "bold"), fg="#000000")
btn2.pack(pady=20)
ventana.mainloop()