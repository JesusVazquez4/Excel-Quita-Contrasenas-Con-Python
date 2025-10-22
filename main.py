import tkinter as tk
from tkinter import filedialog
import re, os, zipfile, shutil

def seleccionar_excel():
    os.makedirs('archivos', exist_ok=True)
    ruta = filedialog.askopenfilename(filetypes=[("Archivos Excel", "*.xlsx")])
    if ruta:
        with zipfile.ZipFile(ruta, 'r') as archivo_zip:
            archivo_zip.extractall('archivos')
        print("Archivos extraídos con éxito.")

        for carpeta in os.listdir('archivos'):
            if carpeta == 'xl':
                for subcarpeta in os.listdir(os.path.join('archivos', carpeta)):
                    if subcarpeta == 'worksheets':
                        for hoja in os.listdir(os.path.join('archivos', carpeta, subcarpeta)):
                            with open(os.path.join('archivos', carpeta, subcarpeta, hoja), 'r', encoding='utf-8') as archivo:
                                contenido = archivo.read()

                            inicio = '<sheetProtection'
                            fin = '/>'

                            nuevo_contenido = re.sub(f'{inicio}.*?{fin}', '', contenido, flags=re.DOTALL)
                            archivo.close()

                            with open(os.path.join('archivos', carpeta, subcarpeta, hoja), 'w', encoding='utf-8') as n_archivo:
                                n_archivo.write(nuevo_contenido)
                            n_archivo.close()
        
        with zipfile.ZipFile('modificado.xlsx', 'w', zipfile.ZIP_DEFLATED) as zip_ref:
            for root, dirs, files in os.walk('archivos'):
                for file in files:
                    ruta_completa = os.path.join(root, file)
                    ruta_relativa = os.path.relpath(ruta_completa, 'archivos')
                    zip_ref.write(ruta_completa, ruta_relativa)

        print("Archivo modificado con éxito.")
        shutil.rmtree('archivos')

ventana = tk.Tk()
ventana.title("Desbloquear hojas de Excel")
ventana.geometry("400x80")
ventana.config(bg="#000000", background="#0C7308", borderwidth=5, border=5, relief="groove")
btn2 = tk.Button(ventana, text="Seleccionar Excel", command=seleccionar_excel)
btn2.config(background="#FFFFFF", relief="solid", borderwidth=2, border=2, font=("Arial", 12, "bold"), fg="#000000")
btn2.pack(pady=20)
ventana.mainloop()