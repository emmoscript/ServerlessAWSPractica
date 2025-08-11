# 🤝 Guía de Contribución

¡Gracias por tu interés en contribuir al Sistema de Actores Serverless! Este documento proporciona las pautas para contribuir al proyecto.

## 📋 Tabla de Contenidos

- [Cómo Contribuir](#cómo-contribuir)
- [Configuración del Entorno](#configuración-del-entorno)
- [Estándares de Código](#estándares-de-código)
- [Proceso de Pull Request](#proceso-de-pull-request)
- [Reportar Bugs](#reportar-bugs)
- [Solicitar Features](#solicitar-features)

## 🚀 Cómo Contribuir

### Tipos de Contribuciones

Aceptamos los siguientes tipos de contribuciones:

- 🐛 **Bug fixes**: Corrección de errores
- ✨ **New features**: Nuevas funcionalidades
- 📚 **Documentation**: Mejoras en documentación
- 🧪 **Tests**: Nuevas pruebas o mejoras
- 🔧 **Refactoring**: Mejoras en el código existente
- 🎨 **UI/UX**: Mejoras en la interfaz de usuario

## 🛠️ Configuración del Entorno

### Prerrequisitos

- Python 3.8+
- Node.js 14+
- Git
- AWS CLI (para testing)

### Configuración Local

1. **Fork el repositorio**
   ```bash
   # Ve a GitHub y haz fork del repositorio
   # Luego clona tu fork
   git clone https://github.com/tu-usuario/serverless-actor-model.git
   cd serverless-actor-model
   ```

2. **Configura el entorno de desarrollo**
   ```bash
   # Crear entorno virtual
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   
   # Instalar dependencias
   pip install -r requirements.txt
   npm install
   ```

3. **Configura el upstream**
   ```bash
   git remote add upstream https://github.com/original-owner/serverless-actor-model.git
   ```

## 📝 Estándares de Código

### Python

- **PEP 8**: Seguir las convenciones de estilo de Python
- **Type hints**: Usar type hints en todas las funciones
- **Docstrings**: Documentar todas las funciones y clases
- **Line length**: Máximo 88 caracteres por línea

### JavaScript/Node.js

- **ESLint**: Seguir las reglas de ESLint configuradas
- **Prettier**: Usar Prettier para formateo
- **JSDoc**: Documentar funciones importantes

### Estructura de Archivos

```
src/
├── actors/           # Implementación de actores
├── models.py         # Modelos de datos
├── main.py          # Aplicación FastAPI
└── actor_service.py # Servicio principal
```

### Convenciones de Naming

- **Clases**: PascalCase (`SupervisorActor`)
- **Funciones/Variables**: snake_case (`process_task`)
- **Constantes**: UPPER_SNAKE_CASE (`MAX_WORKERS`)
- **Archivos**: snake_case (`supervisor_actor.py`)

## 🔄 Proceso de Pull Request

### 1. Crear una Rama

```bash
# Actualizar tu rama principal
git checkout main
git pull upstream main

# Crear una nueva rama para tu feature
git checkout -b feature/nombre-de-tu-feature
```

### 2. Hacer Cambios

- Escribe código limpio y bien documentado
- Añade pruebas para nuevas funcionalidades
- Actualiza la documentación si es necesario
- Asegúrate de que todas las pruebas pasen

### 3. Commit y Push

```bash
# Añadir cambios
git add .

# Hacer commit con mensaje descriptivo
git commit -m "feat: añadir nueva funcionalidad X"

# Push a tu fork
git push origin feature/nombre-de-tu-feature
```

### 4. Crear Pull Request

1. Ve a tu fork en GitHub
2. Haz clic en "New Pull Request"
3. Selecciona tu rama de feature
4. Llena la plantilla de Pull Request
5. Envía el PR

### Plantilla de Pull Request

```markdown
## 📋 Descripción

Breve descripción de los cambios realizados.

## 🎯 Tipo de Cambio

- [ ] Bug fix (cambio que corrige un issue)
- [ ] New feature (cambio que añade funcionalidad)
- [ ] Breaking change (fix o feature que causa que funcionalidad existente no funcione como esperado)
- [ ] Documentation update

## 🧪 Testing

- [ ] Pruebas locales ejecutadas
- [ ] Pruebas de integración ejecutadas
- [ ] Documentación actualizada

## 📸 Screenshots (si aplica)

Añadir screenshots si los cambios afectan la UI.

## ✅ Checklist

- [ ] Mi código sigue las guías de estilo del proyecto
- [ ] He realizado una auto-review de mi código
- [ ] He comentado mi código, especialmente en áreas difíciles de entender
- [ ] He hecho los cambios correspondientes en la documentación
- [ ] Mis cambios no generan nuevos warnings
- [ ] He añadido pruebas que prueban que mi fix es efectivo o que mi feature funciona
- [ ] Las pruebas nuevas y existentes pasan localmente con mis cambios
- [ ] Cualquier cambio dependiente ha sido mergeado y publicado en módulos downstream

## 🔗 Issues Relacionados

Closes #(issue number)
```

## 🐛 Reportar Bugs

### Antes de Reportar

1. Verifica que el bug no haya sido reportado ya
2. Asegúrate de que estás usando la última versión
3. Intenta reproducir el bug en un entorno limpio

### Plantilla de Bug Report

```markdown
## 🐛 Descripción del Bug

Descripción clara y concisa del bug.

## 🔄 Pasos para Reproducir

1. Ve a '...'
2. Haz clic en '...'
3. Scroll down to '...'
4. Ver error

## ✅ Comportamiento Esperado

Descripción clara de lo que debería pasar.

## 📸 Screenshots

Si aplica, añadir screenshots para ayudar a explicar el problema.

## 🖥️ Información del Sistema

- OS: [e.g. Windows 10, macOS 12.0]
- Python Version: [e.g. 3.8.10]
- Node.js Version: [e.g. 16.13.0]
- AWS CLI Version: [e.g. 2.4.0]

## 📋 Contexto Adicional

Cualquier otra información sobre el problema aquí.
```

## 💡 Solicitar Features

### Plantilla de Feature Request

```markdown
## 🚀 Descripción de la Feature

Descripción clara y concisa de la feature que te gustaría ver implementada.

## 🎯 Problema que Resuelve

Descripción del problema que esta feature resolvería.

## 💭 Solución Propuesta

Descripción de la solución que propones.

## 🔄 Alternativas Consideradas

Descripción de cualquier solución alternativa que hayas considerado.

## 📋 Contexto Adicional

Cualquier otra información o screenshots sobre la feature request aquí.
```

## 📚 Recursos Adicionales

- [Documentación del Proyecto](README.md)
- [Guías de Estilo de Python](https://www.python.org/dev/peps/pep-0008/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub Flow](https://guides.github.com/introduction/flow/)

## 🎉 Reconocimiento

Todas las contribuciones serán reconocidas en el archivo [CONTRIBUTORS.md](CONTRIBUTORS.md).

---

¡Gracias por contribuir al Sistema de Actores Serverless! 🚀
