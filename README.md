# restaurante_app

## Autor
Joseph Bolívar Montoya Arias

## Descripción
Sistema básico de gestión para un restaurante, desarrollado en Python bajo principios de **Programación Orientada a Objetos** y aplicando los principios **SOLID**.  
El sistema permite registrar y listar productos, bebidas y clientes mediante un menú interactivo en consola.

---

## 📂 Estructura del proyecto

restaurante_app/
├── modelos/
│   ├── init.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
├── servicios/
│   ├── init.py
│   └── restaurante.py
└── main.py
README.md

Código

---

## 🧩 Responsabilidad de cada archivo

- **modelos/producto.py**  
  Contiene la clase `Producto`, que representa los datos comunes de los productos del restaurante.  
  Atributos: `codigo`, `nombre`, `categoria`, `precio`.  
  Método: `mostrar_informacion()`.

- **modelos/bebida.py**  
  Contiene la clase `Bebida`, hija de `Producto`.  
  Atributos adicionales: `tamaño`, `envase`.  
  Sobrescribe el método `mostrar_informacion()` para mostrar datos específicos de bebidas.

- **modelos/cliente.py**  
  Contiene la clase `Cliente`.  
  Atributos: `identificacion`, `nombre`, `correo`.  
  Método: `mostrar_informacion()`.

- **servicios/restaurante.py**  
  Contiene la clase `Restaurante`.  
  Administra listas de productos y clientes.  
  Métodos: registrar y listar productos, registrar y listar clientes.  
  Incluye validación para evitar duplicados.

- **main.py**  
  Punto de arranque del sistema.  
  Presenta el menú interactivo, solicita datos mediante `input()` y coordina la interacción con el servicio `Restaurante`.

---

## ⚙️ Principios SOLID aplicados

- **SRP (Responsabilidad Única)**  
  Cada clase cumple una función específica:  
  - `Producto` y `Bebida` representan productos.  
  - `Cliente` representa clientes.  
  - `Restaurante` administra colecciones.  
  - `main.py` coordina la interacción por consola.

- **OCP (Abierto/Cerrado)**  
  La clase `Bebida` amplía el sistema sin modificar la lógica general de `Restaurante`.

- **LSP (Sustitución de Liskov)**  
  `Bebida` se utiliza como `Producto` en la misma lista, aplicando polimorfismo en el método `mostrar_informacion()`.

---

## ▶️ Instrucciones de ejecución

1. Clonar el repositorio:
   ```bash
   git clone <URL-del-repositorio>
   cd restaurante_app
Ejecutar el programa desde consola:

bash
python main.py
Interactuar con el menú:

Código
========================================
        SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Registrar bebida
3. Registrar cliente
----------------------------------------
4. Listar productos
5. Listar clientes
----------------------------------------
6. Salir
📌 Reflexión final
Este proyecto demuestra que un sistema puede mantenerse organizado y escalable cuando cada clase cumple una responsabilidad única y las relaciones de herencia se aplican de manera coherente.
La aplicación de los principios SOLID asegura que el código sea mantenible, extensible y fácil de comprender, lo cual es fundamental en proyectos reales de software.