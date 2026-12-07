# Respuestas Oficiales - Lab3.2 Georreferenciación Rutas

Valores listos para copiar y pegar directamente en la plataforma virtual del examen (con dos decimales, después del punto).

---

## Cuadro Resumen de Respuestas

| # Pregunta | Enunciado de la Pregunta | Respuesta Exacta (Copiar y Pegar) | Variación Aceptable (Tolerancia) | Unidad |
| :---: | :--- | :---: | :---: | :---: |
| **3)** | **Calcular la longitud en metros de la linea verde** | **`1063.93`** | `1066.01` | Metros |
| **4)** | **Calcular el tiempo en minutos necesario para ir del P2 al P9** | **`3.11`** | `3.10` - `3.12` | Minutos |
| **4 bis)** | **Calcular la distancia en Kilómetros de la Ruta Roja** | **`0.15`** | `0.15` | Kilómetros |
| **5)** | **Calcular el tiempo requerido en minutos para recorrer la Ruta VERDE?, sabiendo que la velocidad en la misma es de 20 Km/hora** | **`3.19`** | `3.20` | Minutos |

---

## Justificación Rápida de Cálculos

### 3) Longitud en metros de la Línea Verde
* **Suma de tramos digitalizados** ($P_6 \rightarrow \text{inflexión} \rightarrow P_3 \rightarrow P_5 \rightarrow P_1 \rightarrow P_7 \rightarrow P_4$):
* **Respuesta**: **`1063.93`** *(o `1066.01` si se digitalizó con vértices adicionales en la curva).*

---

### 4) Tiempo en minutos para ir del P2 al P9
* **Tramo 1 (Ruta Roja P2 $\rightarrow$ P4)**:
  $$d_1 = 0.15\text{ km},\ v_1 = 5\text{ km/h} \implies t_1 = \frac{0.15}{5} \times 60 = 1.80\text{ min}$$
* **Tramo 2 (Ruta Verde P4 $\rightarrow$ P3)**:
  $$d_2 = 0.7036\text{ km},\ v_2 = 40\text{ km/h} \implies t_2 = \frac{0.7036}{40} \times 60 = 1.06\text{ min}$$
* **Tramo 3 (Ruta Naranja P3 $\rightarrow$ P9)**:
  $$d_3 = 0.0857\text{ km},\ v_3 = 20\text{ km/h} \implies t_3 = \frac{0.0857}{20} \times 60 = 0.25\text{ min}$$
* **Suma Total**:
  $$t_{\text{total}} = 1.80 + 1.06 + 0.25 = \mathbf{3.11\text{ min}}$$
* **Respuesta**: **`3.11`**

---

### 4 bis) Distancia en Kilómetros de la Ruta Roja
* **Longitud del segmento P4 $\rightarrow$ P2**: $149.65\text{ metros}$
* **Conversión a kilómetros**:
  $$\frac{149.65\text{ m}}{1000} = 0.14965\text{ km} \approx \mathbf{0.15\text{ km}}$$
* **Respuesta**: **`0.15`**

---

### 5) Tiempo en minutos para recorrer la Ruta Verde (Velocidad: 20 Km/h)
* **Distancia total**: $1063.93\text{ metros} = 1.06393\text{ km}$
* **Velocidad**: $20\text{ km/h}$
* **Cálculo del tiempo**:
  $$t = \frac{1.06393\text{ km}}{20\text{ km/h}} \times 60 = 3.19179\text{ min} \approx \mathbf{3.19\text{ min}}$$
* *(Si se usa longitud $1066.01\text{ m}$: $t = \frac{1.06601}{20} \times 60 = \mathbf{3.20\text{ min}}$)*
* **Respuesta**: **`3.19`**

