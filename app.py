from flask import Flask, render_template, jsonify
import numpy as np
from sklearn.datasets import fetch_lfw_people
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report
import io
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)

# Variables globales para el modelo
modelo = None
X_test = None
y_test = None
personas = None
h = None
w = None

def entrenar_modelo():
    global modelo, X_test, y_test, personas, h, w
    
    print("Descargando dataset LFW...")
    lfw = fetch_lfw_people(min_faces_per_person=10, resize=0.4)
    X = lfw.data
    y = lfw.target
    personas_temp = lfw.target_names
    
    # Filtrar solo 5 clases
    mask = y < 5
    X, y = X[mask], y[mask]
    personas = personas_temp[:5]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    
    modelo = KNeighborsClassifier(n_neighbors=5)
    modelo.fit(X_train, y_train)
    
    # Calcular dimensiones de imagen
    vector_largo = X_test[0].shape[0]
    for height in range(20, 100):
        if vector_largo % height == 0:
            width = vector_largo // height
            if height * width == vector_largo:
                h = height
                w = width
                break
    
    print("Modelo entrenado exitosamente!")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict')
def predict():
    if modelo is None:
        return jsonify({'error': 'Modelo no entrenado'}), 500
    
    # Predecir en todo el conjunto de prueba
    y_pred = modelo.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    # Seleccionar una imagen aleatoria
    idx = np.random.randint(0, len(X_test))
    img = X_test[idx].reshape(h, w)
    
    # Crear gráfico
    plt.figure(figsize=(6, 6))
    plt.imshow(img, cmap='gray')
    plt.title(
        f'Real: {personas[y_test[idx]]}\n'
        f'Predicción: {personas[y_pred[idx]]}',
        fontsize=14
    )
    plt.axis('off')
    
    # Convertir a base64
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    
    return jsonify({
        'accuracy': f'{acc*100:.2f}',
        'real': personas[y_test[idx]],
        'predicted': personas[y_pred[idx]],
        'image': img_base64,
        'total_tests': len(X_test)
    })

@app.route('/metrics')
def metrics():
    if modelo is None:
        return jsonify({'error': 'Modelo no entrenado'}), 500
    
    y_pred = modelo.predict(X_test)
    report = classification_report(y_test, y_pred, target_names=personas, output_dict=True)
    
    return jsonify(report)

if __name__ == '__main__':
    entrenar_modelo()
    app.run(host='0.0.0.0', port=5000, debug=False)
