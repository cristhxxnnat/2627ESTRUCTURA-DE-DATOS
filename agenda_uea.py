"""Agenda telefónica de consola para la Guía de Prácticas #01."""

import ctypes


MAX_CONTACTOS = 50
CATEGORIAS = ("Familia", "Trabajo", "Otro")
ESTADOS_FAVORITO = ("No favorito", "Favorito")


def correo_valido(correo: str) -> bool:
    """Comprueba usuario, arroba y dominio con punto."""
    if correo.count("@") != 1 or any(caracter.isspace() for caracter in correo):
        return False

    usuario, dominio = correo.split("@", 1)
    return (
        bool(usuario)
        and bool(dominio)
        and "." in dominio
        and not dominio.startswith(".")
        and not dominio.endswith(".")
        and ".." not in dominio
    )


class Contacto:
    """Registro encapsulado de un contacto."""

    def __init__(
        self,
        nombre: str,
        telefono: str,
        correo: str,
        categoria: str,
        edad: int,
        estatura: float,
        favorito: bool,
    ) -> None:
        self._nombre = ""
        self._telefono = ""
        self._correo = ""
        self._categoria = ""
        self._edad = 0
        self._estatura = 0.0
        self._favorito = False

        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        self.categoria = categoria
        self.edad = edad
        self.estatura = estatura
        self.favorito = favorito

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def telefono(self) -> str:
        return self._telefono

    @telefono.setter
    def telefono(self, valor: str) -> None:
        telefono = str(valor).strip()
        if not telefono.isdigit() or not 7 <= len(telefono) <= 10:
            raise ValueError("El teléfono debe tener entre 7 y 10 dígitos.")
        self._telefono = telefono

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        correo = str(valor).strip()
        if not correo_valido(correo):
            raise ValueError("El correo debe tener usuario, @ y dominio.")
        self._correo = correo

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        if valor not in CATEGORIAS:
            raise ValueError("Categoría inválida.")
        self._categoria = valor

    @property
    def edad(self) -> int:
        return self._edad

    @edad.setter
    def edad(self, valor: int) -> None:
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise ValueError("La edad debe ser un número entero.")
        if not 0 <= valor <= 120:
            raise ValueError("La edad debe estar entre 0 y 120.")
        self._edad = valor

    @property
    def estatura(self) -> float:
        return self._estatura

    @estatura.setter
    def estatura(self, valor: float) -> None:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("La estatura debe ser un número real.")
        estatura = float(valor)
        if not 0.5 <= estatura <= 2.5:
            raise ValueError("La estatura debe estar entre 0.5 y 2.5 metros.")
        self._estatura = estatura

    @property
    def favorito(self) -> bool:
        return self._favorito

    @favorito.setter
    def favorito(self, valor: bool) -> None:
        if not isinstance(valor, bool):
            raise ValueError("Favorito debe ser lógico: verdadero o falso.")
        self._favorito = valor

    def __str__(self) -> str:
        estado = "Sí" if self._favorito else "No"
        return (
            f"{self._nombre} | Tel: {self._telefono} | Correo: {self._correo} "
            f"| Categoría: {self._categoria} | Edad: {self._edad} "
            f"| Estatura: {self._estatura:.2f} m | Favorito: {estado}"
        )


class AgendaTelefonica:
    """Agenda con vector fijo y matriz fija de reporte."""

    def __init__(self) -> None:
        # py_object crea un vector fijo de 50 posiciones sin usar list.
        self._contactos = (ctypes.py_object * MAX_CONTACTOS)()
        self._cantidad = 0
        # Matriz fija de 3 categorías por 2 estados de favorito.
        self._resumen = ((ctypes.c_int * 2) * len(CATEGORIAS))()

    @property
    def cantidad(self) -> int:
        return self._cantidad

    def agregar(self, contacto: Contacto) -> bool:
        if not isinstance(contacto, Contacto):
            raise TypeError("Solo se pueden agregar objetos Contacto.")
        if self._cantidad >= MAX_CONTACTOS:
            return False

        indice_categoria = CATEGORIAS.index(contacto.categoria)
        indice_favorito = 1 if contacto.favorito else 0
        self._contactos[self._cantidad] = contacto
        self._cantidad += 1
        self._resumen[indice_categoria][indice_favorito] += 1
        return True

    def visualizar_todos(self) -> bool:
        if self._cantidad == 0:
            print("La agenda está vacía.")
            return False

        print("\n=== TODOS LOS CONTACTOS ===")
        for indice in range(self._cantidad):
            print(f"{indice + 1}. {self._contactos[indice]}")
        return True

    def consultar(self, criterio: str, valor: object) -> int:
        coincidencias = 0
        print(f"\n=== RESULTADOS POR {criterio.upper()} ===")

        for indice in range(self._cantidad):
            contacto = self._contactos[indice]
            coincide = False

            if criterio == "nombre":
                coincide = valor in contacto.nombre.lower()
            elif criterio == "categoria":
                coincide = contacto.categoria == valor
            elif criterio == "favorito":
                coincide = contacto.favorito == valor

            if coincide:
                print(f"{coincidencias + 1}. {contacto}")
                coincidencias += 1

        if coincidencias == 0:
            print("No se encontraron coincidencias.")
        return coincidencias

    def mostrar_reporte(self) -> None:
        print("\n=== REPORTE: CATEGORÍA x FAVORITO ===")
        print(f"{'Categoría':<12}{ESTADOS_FAVORITO[0]:>16}{ESTADOS_FAVORITO[1]:>12}")
        for indice_categoria, categoria in enumerate(CATEGORIAS):
            no_favorito = self._resumen[indice_categoria][0]
            favorito = self._resumen[indice_categoria][1]
            print(f"{categoria:<12}{no_favorito:>16}{favorito:>12}")


def leer_entrada(mensaje: str) -> str:
    """Lee entrada de consola y controla fin de entrada o interrupción."""
    try:
        return input(mensaje).strip()
    except EOFError:
        print("\nEntrada finalizada. Se vuelve al menú.")
        return ""
    except KeyboardInterrupt:
        print("\nOperación interrumpida. Se vuelve al menú.")
        return ""


def leer_texto(mensaje: str) -> str:
    while True:
        texto = leer_entrada(mensaje)
        if texto:
            return texto
        print("Error: el texto no puede estar vacío.")


def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    while True:
        texto = leer_entrada(mensaje)
        try:
            # int convierte texto a entero, adecuado para edad y opciones.
            valor = int(texto)
            if minimo <= valor <= maximo:
                return valor
            print(f"Error: ingrese un entero entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: debe ingresar un número entero.")


def leer_real(mensaje: str, minimo: float, maximo: float) -> float:
    while True:
        texto = leer_entrada(mensaje)
        try:
            # float convierte texto a real, adecuado para una medida física.
            valor = float(texto)
            if minimo <= valor <= maximo:
                return valor
            print(f"Error: ingrese un número entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: debe ingresar un número real.")


def leer_telefono() -> str:
    while True:
        telefono = leer_entrada("Teléfono (7-10 dígitos): ")
        if telefono.isdigit() and 7 <= len(telefono) <= 10:
            return telefono
        print("Error: el teléfono debe tener entre 7 y 10 dígitos.")


def leer_correo() -> str:
    while True:
        correo = leer_entrada("Correo (usuario@dominio.ext): ")
        if correo_valido(correo):
            return correo
        print("Error: el correo debe tener usuario, @ y dominio.")


def leer_categoria() -> str:
    while True:
        print("Categorías: 1=Familia, 2=Trabajo, 3=Otro")
        opcion = leer_entero("Seleccione categoría: ", 1, len(CATEGORIAS))
        return CATEGORIAS[opcion - 1]


def leer_favorito() -> bool:
    while True:
        respuesta = leer_entrada("¿Es favorito? (s/n): ").lower()
        if respuesta in ("s", "n"):
            # bool representa un valor lógico; se convierte desde s/n.
            return bool(respuesta == "s")
        print("Error: responda solo s o n.")


def registrar_contacto(agenda: AgendaTelefonica) -> None:
    if agenda.cantidad >= MAX_CONTACTOS:
        print("Error: la agenda está llena.")
        return

    print("\n=== REGISTRAR CONTACTO ===")
    nombre = leer_texto("Nombre: ")
    telefono = leer_telefono()
    correo = leer_correo()
    categoria = leer_categoria()
    edad = leer_entero("Edad (0-120): ", 0, 120)
    estatura = leer_real("Estatura en metros (0.5-2.5): ", 0.5, 2.5)
    favorito = leer_favorito()

    try:
        contacto = Contacto(
            nombre,
            telefono,
            correo,
            categoria,
            edad,
            estatura,
            favorito,
        )
        if agenda.agregar(contacto):
            print("Contacto registrado correctamente.")
        else:
            print("Error: la agenda está llena.")
    except (TypeError, ValueError) as error:
        print(f"Error al crear el contacto: {error}")


def consultar_contacto(agenda: AgendaTelefonica) -> None:
    if agenda.cantidad == 0:
        print("La agenda está vacía.")
        return

    print("\nConsultar por: 1=Nombre, 2=Categoría, 3=Favorito")
    opcion = leer_entero("Seleccione criterio: ", 1, 3)

    if opcion == 1:
        texto = leer_texto("Nombre o parte del nombre: ").lower()
        agenda.consultar("nombre", texto)
    elif opcion == 2:
        categoria = leer_categoria()
        agenda.consultar("categoria", categoria)
    else:
        favorito = leer_favorito()
        agenda.consultar("favorito", favorito)


def mostrar_menu() -> None:
    print("\n=== AGENDA TELEFÓNICA UEA ===")
    print("1. Registrar contacto")
    print("2. Visualizar todos los contactos")
    print("3. Consultar por criterio")
    print("4. Mostrar reporte de resumen")
    print("5. Salir")


def main() -> None:
    agenda = AgendaTelefonica()

    while True:
        mostrar_menu()
        opcion = leer_entero("Seleccione una opción: ", 1, 5)

        if opcion == 1:
            registrar_contacto(agenda)
        elif opcion == 2:
            agenda.visualizar_todos()
        elif opcion == 3:
            consultar_contacto(agenda)
        elif opcion == 4:
            agenda.mostrar_reporte()
        else:
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    main()
