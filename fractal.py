import numpy as np
import matplotlib.pyplot as plt

def mandelbrot_set(xmin, xmax, ymin, ymax, width, height, max_iter):
    """
    Generates the Mandelbrot set image.
    """
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C, dtype=np.complex128)
    fractal = np.zeros(C.shape, dtype=int)

    for i in range(max_iter):
        mask = np.abs(Z) < 2
        Z[mask] = Z[mask]**2 + C[mask]
        fractal[mask] += 1

    return fractal

# Define plot boundaries
xmin, xmax, ymin, ymax = -2, 1, -1.5, 1.5
width, height = 1000, 1000
max_iter = 300

# Generate Mandelbrot fractal
fractal_image = mandelbrot_set(xmin, xmax, ymin, ymax, width, height, max_iter)

# Plot the fractal
plt.figure(figsize=(10, 10))
plt.imshow(fractal_image, cmap='inferno', extent=[xmin, xmax, ymin, ymax])
plt.colorbar(label="Iterations to Escape")
plt.title("Mandelbrot Set")
plt.xlabel("Real Axis")
plt.ylabel("Imaginary Axis")
plt.show()