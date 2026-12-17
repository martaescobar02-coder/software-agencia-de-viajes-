from base_datos.base_datos import crear_tablas
from dominio.interfax import InterfazViajesAventura


def main():
    crear_tablas()
    aplicacion = InterfazViajesAventura()
    aplicacion.mainloop()


if __name__ == "__main__":
    main()