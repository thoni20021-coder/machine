# 🧠 Reconocimiento Facial con Flask y KNN

Aplicación web de reconocimiento facial usando K-Nearest Neighbors y el dataset LFW (Labeled Faces in the Wild).

## 📋 Características

- ✅ Clasificación de rostros en tiempo real
- ✅ Interfaz web moderna y responsive
- ✅ Entrenamiento automático del modelo al iniciar
- ✅ Visualización de resultados con imágenes
- ✅ Métricas de precisión en tiempo real
- ✅ Dockerizado para fácil deployment

## 🚀 Instalación y Uso

### Opción 1: Ejecución Local (sin Docker)
```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar la aplicación
python app.py
```

Abre tu navegador en: http://localhost:5000

### Opción 2: Con Docker
```bash
# Construir la imagen
docker build -t flask-lfw-app .

# Ejecutar el contenedor
docker run -p 5000:5000 flask-lfw-app
```

Abre tu navegador en: http://localhost:5000

### Opción 3: Con Docker Compose
```bash
# Ejecutar
docker-compose up --build

# Detener
docker-compose down
```

## 📦 Tecnologías Utilizadas

- **Flask**: Framework web de Python
- **scikit-learn**: Machine Learning (KNN Classifier)
- **NumPy**: Procesamiento numérico
- **Matplotlib**: Visualización de imágenes
- **Gunicorn**: Servidor WSGI para producción
- **Docker**: Containerización

## 📊 Dataset

Utiliza el dataset **LFW (Labeled Faces in the Wild)** que contiene más de 13,000 imágenes de rostros de personas famosas.

- Se filtran las 5 personas con más imágenes
- División: 70% entrenamiento, 30% prueba
- Redimensionado automático para optimización

## 🌐 Deploy en Railway

1. Sube el código a GitHub
2. Ve a [railway.app](https://railway.app)
3. Crea un nuevo proyecto desde GitHub
4. Railway detectará automáticamente el Dockerfile
5. Genera un dominio público
6. ¡Listo!

## ⚡ Endpoints API

- `GET /` - Página principal con interfaz web
- `GET /predict` - Realiza una predicción aleatoria
- `GET /metrics` - Retorna métricas del modelo

## 📝 Notas

- El primer inicio puede tardar 3-5 minutos (descarga del dataset ~200MB)
- Se entrena automáticamente al iniciar la aplicación
- Precisión típica: 85-95%

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👨‍💻 Autor

Creado para demostración de Machine Learning con Flask