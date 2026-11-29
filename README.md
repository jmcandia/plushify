# Plushify

Aplicación web para donar y adoptar peluches. Las personas registradas publican los peluches que quieren donar, ven los de la comunidad y adoptan los que siguen disponibles.

## Funcionalidades

- **Registro e inicio de sesión** con validaciones; los errores se muestran junto a cada campo.
  - Nombre y apellido con al menos 2 caracteres.
  - E-mail con formato válido y único.
  - Contraseña de al menos 8 caracteres, igual a su confirmación.
- **Página principal**: saluda al usuario ("Bienvenido {nombre}") y lista todos los peluches, cada uno con su donador y su estado (Disponible / Adoptado).
- **Donar un peluche**: nombre y descripción son obligatorios, y el nombre no puede repetirse.
- **Editar y borrar**: solo quien donó el peluche puede hacerlo. Al editar, el formulario viene con los datos actuales y se permite conservar el mismo nombre.
- **Adoptar**: cualquier usuario puede adoptar un peluche disponible que no haya donado él mismo.
- **Detalle del peluche**: muestra el dueño, la descripción, quién lo adoptó (si aplica) y un contador de visitas que sube en cada visita.

Todas las páginas, salvo la de inicio, requieren sesión iniciada.

## Ejecución local

### Requisitos

- [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado. uv descarga Python 3.14 si no lo tienes.

### Pasos

1. **Instala las dependencias** desde la raíz del proyecto:

   ```bash
   uv sync
   ```

2. **Crea el archivo `.env`** a partir del ejemplo:

   En macOS/Linux/Git Bash:

   ```bash
   cp .env.example .env
   ```

   En PowerShell:

   ```bash
   Copy-Item .env.example .env
   ```

3. **Genera una `SECRET_KEY`** y pégala en `.env`, en reemplazo de `replace-with-your-secret-key`:

   ```bash
   uv run python -c "import secrets; print(secrets.token_hex(32))"
   ```

   La app no arranca sin esta variable. `DATABASE_URL` puede quedar con su valor por defecto (`sqlite:///plushify.db`), que crea la base de datos en `instance/plushify.db`.

4. **Crea la base de datos** aplicando las migraciones:

   ```bash
   uv run flask --app plushify db upgrade
   ```

5. **Inicia el servidor de desarrollo**:

   ```bash
   uv run flask --app plushify run --debug
   ```

   Abre <http://127.0.0.1:5000>, crea una cuenta y empieza a donar.

> El modo `--debug` recarga el código automáticamente y activa el depurador interactivo. Úsalo solo en tu máquina, nunca en un servidor público.

## Requisitos de aprobación

**Requisitos mínimos:**

- [X] Inicio de sesión y Registro con validaciones:
  - [X] Los errores de validación se deben mostrar en la página.
  - [X] Cerrar sesión.
- [X] Página Principal:
  - [X] El botón "Borrar" aparece si el usuario conectado donó el peluche.
  - [X] El botón Borrar elimina el libro de la base de datos.
  - [X] El botón "Editar" aparece si el usuario conectado donó el peluche.
  - [X] El botón Editar redirecciona a la página Editar.
  - [X] La página principal debe decir "Bienvenido {{ nombre de usuario }}"
- [X] El enlace "Ver" redirecciona a la página individual de cada peluche.
- [X] Crear una nueva donación:
  - [X] Esta pantalla solo es accesada si el usuario inició sesión
  - [X] Validar que los campos no estén vacíos
- [X] Editar una donación:
  - [X] Esta pantalla solo es accesada si el usuario inició sesión
  - [X] Mismas validaciones que la creación
  - [X] Los campos están pre-populados con la información actual de ese peluche desde la base de datos.
- [X] HTML y CSS deben reflejar la estructura como mínimo al 75% de precisión.

**Bonus:**

- [X] El usuario es capaz de Adoptar un peluche
- [X] Se muestra cuáles de los peluches están Adoptados
- [X] El nombre del peluche debe ser único
- [X] En la edición, implementar las mismas validaciones. El nombre del peluche puede ser el mismo que en antes
- [X] En los detalles del peluche se muestra quién lo adoptó (en caso de aplicar)
- [X] En los detalles del peluche se muestra cuántas personas han ingresado a esa página, es decir cada visita a esa página específica debe de aumentar el contador de vistas de ese peluche en 1.

## Autor

José Miguel Candia — [GitHub](https://github.com/jmcandia) | [LinkedIn](https://linkedin.com/in/jmcandia)

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo [`LICENSE`](LICENSE) para más detalles.
