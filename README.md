```mermaid
classDiagram
    class Tk {
        <<tkinter.Tk>>
    }

    class RegistroIngreso {
        +str nombre
        +str documento
        +str motivo
        +str transporte
        +str placa
        +str hora_entrada
        +str hora_salida
        +str estado
        +__init__(nombre, documento, motivo, transporte, placa)
        +marcar_salida() bool
    }

    class VentanaPorteria {
        +list~RegistroIngreso~ registros
        +tk.StringVar nombre_var
        +tk.StringVar documento_var
        +tk.StringVar motivo_var
        +tk.StringVar transporte_var
        +tk.StringVar placa_var
        +tk.StringVar filtro_var
        +ttk.Treeview tabla
        +__init__()
        -_construir_interfaz()
        +registrar_entrada()
        +marcar_salida()
        +limpiar_campos()
        +refrescar_tabla()
    }

    Tk <|-- VentanaPorteria : hereda de
    VentanaPorteria "1" *-- "0..*" RegistroIngreso : gestiona en registros
```
