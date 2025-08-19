import sys
import numpy as np
from PIL import Image
# Plot the binary images
import matplotlib.pyplot as plt

def load_image_as_binary_array(filepath):
    """Load a PNG image and convert it to a binary array."""
    image = Image.open(filepath).convert('L')  # Convert to grayscale
    binary_array = np.array(image) < 128  # Threshold to binary
    return binary_array

def find_points(binary_array):
    """Find the points (indices) where the binary array is True."""
    points = np.argwhere(binary_array)
    return points

def combine_projections(xy_points, xz_points):
    """Combine the x-y and x-z projections to form a 3D curve efficiently."""
    curve_3d = []
    # Precompute a dictionary mapping x coordinate to list of z values
    xz_dict = {}
    for x, z in xz_points:
        if x in xz_dict:
            xz_dict[x].append(z)
        else:
            xz_dict[x] = [z]
    for x, y in xy_points:
        for z in xz_dict.get(x, []):
            curve_3d.append([x, y, z])
    return curve_3d

# Combine 2 binary arrays into a 3D curve
def combine(xy, xz):
    for x in range(xy.shape[0]):
        pass
        

def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py <xy_projection.png> <xz_projection.png>")
        sys.exit(1)

    xy_file = sys.argv[1]
    xz_file = sys.argv[2]

    # Load images and convert to binary arrays
    xy_binary = load_image_as_binary_array(xy_file)
    xz_binary = load_image_as_binary_array(xz_file)


    plt.figure(figsize=(10, 5))

    # Plot xy projection
    plt.subplot(1, 2, 1)
    plt.title("XY Projection")
    plt.imshow(xy_binary, cmap='gray')
    plt.axis('off')

    # Plot xz projection
    plt.subplot(1, 2, 2)
    plt.title("XZ Projection")
    plt.imshow(xz_binary, cmap='gray')
    plt.axis('off')

    plt.tight_layout()
    plt.show()

    # Find points in each projection
    xy_points = find_points(xy_binary)
    xz_points = find_points(xz_binary)

    # Combine projections to form 3D curve
    curve_3d = combine_projections(xy_points, xz_points)

    # Plot the 3D curve from the combined projections
    if curve_3d:
        from mpl_toolkits.mplot3d import Axes3D  # Required for 3D plotting
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')
        x_vals, y_vals, z_vals = zip(*curve_3d)
        ax.scatter(x_vals, y_vals, z_vals, c='b', marker='o')
        ax.set_title("3D Curve from Projections")
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")
        plt.show()
    else:
        print("No 3D curve points were generated.")

if __name__ == "__main__":
    main()