from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk


class RegistroIngreso:
    def __init__(self, nombre, documento, motivo, transporte, placa):
        self.nombre = nombre
        self.documento = documento
        self.motivo = motivo
        self.transporte = transporte
        self.placa = placa
        self.hora_entrada = datetime.now().strftime("%H:%M:%S")
        self.hora_salida = "-"
        self.estado = "Adentro"

    def marcar_salida(self):
        if self.estado == "Salió":
            return False
        self.hora_salida = datetime.now().strftime("%H:%M:%S")
        self.estado = "Salió"
        return True


class VentanaPorteria(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Control de Ingreso - Portería")
        self.geometry("820x480")
        self.registros = []

        self.nombre_var = tk.StringVar()
        self.documento_var = tk.StringVar()
        self.motivo_var = tk.StringVar()
        self.transporte_var = tk.StringVar(value="A pie")
        self.placa_var = tk.StringVar()
        self.filtro_var = tk.StringVar(value="Todos")

        self._construir_interfaz()

    def _construir_interfaz(self):
        form = ttk.LabelFrame(self, text="Registrar ingreso", padding=10)
        form.pack(fill="x", padx=12, pady=(10, 6))

        ttk.Label(form, text="Nombre:").grid(row=0, column=0, sticky="w", padx=4, pady=4)
        ttk.Entry(form, textvariable=self.nombre_var, width=22).grid(row=0, column=1, padx=4, pady=4)

        ttk.Label(form, text="Documento:").grid(row=0, column=2, sticky="w", padx=4, pady=4)
        ttk.Entry(form, textvariable=self.documento_var, width=18).grid(row=0, column=3, padx=4, pady=4)

        ttk.Label(form, text="Motivo:").grid(row=0, column=4, sticky="w", padx=4, pady=4)
        ttk.Entry(form, textvariable=self.motivo_var, width=20).grid(row=0, column=5, padx=4, pady=4)

        ttk.Label(form, text="Medio transporte:").grid(row=1, column=0, sticky="w", padx=4, pady=4)
        combo = ttk.Combobox(
            form,
            textvariable=self.transporte_var,
            values=["A pie", "Bicicleta", "Moto", "Carro", "Camión"],
            state="readonly",
            width=19,
        )
        combo.grid(row=1, column=1, padx=4, pady=4)

        ttk.Label(form, text="Placa:").grid(row=1, column=2, sticky="w", padx=4, pady=4)
        ttk.Entry(form, textvariable=self.placa_var, width=18).grid(row=1, column=3, padx=4, pady=4)

        ttk.Button(form, text="Registrar entrada", command=self.registrar_entrada).grid(
            row=1, column=4, padx=6, pady=4
        )
        ttk.Button(form, text="Limpiar", command=self.limpiar_campos).grid(
            row=1, column=5, padx=4, pady=4
        )

        barra = ttk.Frame(self, padding=(12, 4))
        barra.pack(fill="x")

        ttk.Label(barra, text="Mostrar:").pack(side="left", padx=(0, 6))
        filtro_combo = ttk.Combobox(
            barra,
            textvariable=self.filtro_var,
            values=["Todos", "Adentro", "Salió"],
            state="readonly",
            width=14,
        )
        filtro_combo.pack(side="left")
        filtro_combo.bind("<<ComboboxSelected>>", lambda e: self.refrescar_tabla())

        ttk.Button(barra, text="Marcar salida", command=self.marcar_salida).pack(side="right")

        columnas = ("nombre", "documento", "motivo", "transporte", "placa", "entrada", "salida", "estado")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings", height=13)

        encabezados = {
            "nombre": "Nombre",
            "documento": "Documento",
            "motivo": "Motivo",
            "transporte": "Medio transporte",
            "placa": "Placa",
            "entrada": "Entrada",
            "salida": "Salida",
            "estado": "Estado",
        }
        anchos = {
            "nombre": 150,
            "documento": 95,
            "motivo": 130,
            "transporte": 115,
            "placa": 80,
            "entrada": 80,
            "salida": 80,
            "estado": 75,
        }

        for col in columnas:
            self.tabla.heading(col, text=encabezados[col])
            self.tabla.column(col, width=anchos[col], anchor="center")

        self.tabla.pack(fill="both", expand=True, padx=12, pady=(4, 12))

    def registrar_entrada(self):
        nombre = self.nombre_var.get().strip()
        documento = self.documento_var.get().strip()
        motivo = self.motivo_var.get().strip()
        transporte = self.transporte_var.get().strip()
        placa = self.placa_var.get().strip().upper()

        if not nombre or not documento or not motivo:
            messagebox.showwarning("Campos incompletos", "Completa nombre, documento y motivo.")
            return

        if transporte in ("Moto", "Carro", "Camión") and not placa:
            messagebox.showwarning("Placa requerida", "Ingresa la placa para el medio de transporte.")
            return

        if not placa:
            placa = "-"

        nuevo = RegistroIngreso(nombre, documento, motivo, transporte, placa)
        self.registros.append(nuevo)
        self.limpiar_campos()
        self.refrescar_tabla()

    def marcar_salida(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Sin selección", "Selecciona un registro en la tabla.")
            return

        indice = int(seleccion[0])
        registro = self.registros[indice]
        if not registro.marcar_salida():
            messagebox.showinfo("Aviso", "Ese registro ya tiene salida marcada.")
            return

        self.refrescar_tabla()

    def limpiar_campos(self):
        self.nombre_var.set("")
        self.documento_var.set("")
        self.motivo_var.set("")
        self.transporte_var.set("A pie")
        self.placa_var.set("")

    def refrescar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        estado_filtro = self.filtro_var.get()
        for idx, reg in enumerate(self.registros):
            if estado_filtro != "Todos" and reg.estado != estado_filtro:
                continue
            valores = (
                reg.nombre,
                reg.documento,
                reg.motivo,
                reg.transporte,
                reg.placa,
                reg.hora_entrada,
                reg.hora_salida,
                reg.estado,
            )
            self.tabla.insert("", "end", iid=str(idx), values=valores)


if __name__ == "__main__":
    VentanaPorteria().mainloop()