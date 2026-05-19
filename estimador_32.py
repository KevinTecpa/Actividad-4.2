

import numpy as np
import pandas as pd

# Datos de la tabla (4 exámenes, 5 estudiantes)
data = np.array([
    [75, 73, 60, 70, 86],   # Examen 1
    [78, 71, 64, 72, 90],   # Examen 2
    [80, 69, 62, 70, 85],   # Examen 3
    [73, 67, 63, 80, 92]    # Examen 4
])

# Convertir a DataFrame 
df = pd.DataFrame(data, 
                  index=[f'Exam {i}' for i in range(1,5)], 
                  columns=[f'Student {j}' for j in range(1,6)])

# Medias por fila (examen)
row_means = df.mean(axis=1)
# Medias por columna (estudiante)
col_means = df.mean(axis=0)
# Media global
grand_mean = df.values.mean()

# Estimador mu_ij para el examen i, estudiante j
def mu_hat(i, j):
    # i: numero de examen (1..4), j: numero de estudiante (1..5)
    return row_means[f'Exam {i}'] + col_means[f'Student {j}'] - grand_mean

# Calcular mu_32
i, j = 3, 2
estimator = mu_hat(i, j)
observed = df.loc[f'Exam {i}', f'Student {j}']

print(f"Estimador μ_hat_{i}{j} (examen {i}, estudiante {j}): {estimator:.2f}")
print(f"Valor observado: {observed}")