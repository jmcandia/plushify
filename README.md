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

## Requisitos de aprobación

**Requisitos mínimos:**

- [ ] Inicio de sesión y Registro con validaciones:
  - [ ] Los errores de validación se deben mostrar en la página.
  - [ ] Cerrar sesión.
- [ ] Página Principal:
  - [ ] El botón "Borrar" aparece si el usuario conectado donó el peluche.
  - [ ] El botón Borrar elimina el libro de la base de datos.
  - [ ] El botón "Editar" aparece si el usuario conectado donó el peluche.
  - [ ] El botón Editar redirecciona a la página Editar.
  - [ ] La página principal debe decir "Bienvenido {{ nombre de usuario }}"
- [ ] El enlace "Ver" redirecciona a la página individual de cada peluche.
- [ ] Crear una nueva donación:
  - [ ] Esta pantalla solo es accesada si el usuario inició sesión
  - [ ] Validar que los campos no estén vacíos
- [ ] Editar una donación:
  - [ ] Esta pantalla solo es accesada si el usuario inició sesión
  - [ ] Mismas validaciones que la creación
  - [ ] Los campos están pre-populados con la información actual de ese peluche desde la base de datos.
- [ ] HTML y CSS deben reflejar la estructura como mínimo al 75% de precisión.

**Bonus:**

- [ ] El usuario es capaz de Adoptar un peluche
- [ ] Se muestra cuáles de los peluches están Adoptados
- [ ] El nombre del peluche debe ser único
- [ ] En la edición, implementar las mismas validaciones. El nombre del peluche puede ser el mismo que en antes
- [ ] En los detalles del peluche se muestra quién lo adoptó (en caso de aplicar)
- [ ] En los detalles del peluche se muestra cuántas personas han ingresado a esa página, es decir cada visita a esa página específica debe de aumentar el contador de vistas de ese peluche en 1.

## Autor

José Miguel Candia — [GitHub](https://github.com/jmcandia) | [LinkedIn](https://linkedin.com/in/jmcandia)

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo [`LICENSE`](LICENSE) para más detalles.
