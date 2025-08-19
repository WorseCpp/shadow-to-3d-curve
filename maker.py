import numpy as np
from mpl_toolkits.mplot3d import Axes3D
from PIL import Image
from PIL import ImageDraw

import matplotlib.pyplot as plt

# Define the parametric functions
def x(t):
    return np.sqrt(t)

def y(t):
    return t**2

def z(t):
    return t

# Generate parameter values
t = np.linspace(0, 10, 1000)

# Compute the function values
x_vals = x(t)
y_vals = y(t)
z_vals = z(t)

# Create a 3D plot
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')
ax.plot(x_vals, y_vals, z_vals, label='3D Curve', color='blue')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.legend()

# Save the 3D plot
plt.savefig('3d_curve.png')

# Normalize xz_points to fit within the image dimensions
def save_projection_image(points, filename, image_size=(500, 500)):
    # Normalize points to fit within the image dimensions
    normalized_points = ((points - points.min(axis=0)) / (points.max(axis=0) - points.min(axis=0)) * (image_size[0] - 1)).astype(int)

    # Create a white image
    image = np.ones(image_size, dtype=np.uint8) * 255

    # Set the corresponding points to black
    for point in normalized_points:
        image[point[1], point[0]] = 0

    # Create an ImageDraw object for the image
    image_pil = Image.fromarray(image)
    draw = ImageDraw.Draw(image_pil)

    # Draw lines connecting consecutive points
    for i in range(len(normalized_points) - 1):
        start_point = tuple(normalized_points[i])
        end_point = tuple(normalized_points[i + 1])
        draw.line([start_point, end_point], fill=0)

    # Save the image
    image_pil.save(filename)

# Create a 2D plot in the x-y plane using raw numpy arrays
xy_data = np.column_stack((x_vals, y_vals))

save_projection_image(xy_data, 'xy_data_image.png')

# Prepare xz points for projection
xz_points = np.column_stack((x_vals, z_vals))



# Call the function for xz projection
save_projection_image(xz_points, 'xz_data_image.png')