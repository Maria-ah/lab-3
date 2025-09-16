import math
# Function 1 (30): Convert the given polar coordinates (r,θ) to Cartesian coordinates (x,y). 
# This function should take the polar coordinates (r,θ) and return Cartesian coordinates (x,y).
def polar_to_cartesian(r, theta):
    theta_rad = math.radians(theta)
    x = r * math.cos(theta_rad)
    y = r * math.sin(theta_rad)
    return (round(x, 5), round(y, 5))

#calling function 1
r = input("Enter the value of r: ")
theta = input("Enter the value of theta (in degrees): ")
print("Cartesian coordinates (x, y):", polar_to_cartesian(float(r), float(theta)))

# Function 2(30): Convert Cartesian coordinates (x,y) to polar coordinates (r,θ).
# This function should take the Cartesian coordinates (x,y) as input and return the polar coordinates (r,θ).
def cartesian_to_polar(x, y):
    r = math.sqrt(x**2 + y**2)
    theta = math.degrees(math.atan2(y, x))
    return (round(r, 5), round(theta, 5))

#calling function 2
x = input("Enter the value of x: ")
y = input("Enter the value of y: ")
print("Polar coordinates (r, theta):", cartesian_to_polar(float(x), float(y)))

# Function 3 (40): Calculate the position of pendulum for (A, f, ϕ, t).
# This function should take (A, f, ϕ, t) as input and return the position value x.
def pendulum_position(A, f, phi, t):
    phi_rad = math.radians(phi)
    x = A * math.sin(2 * math.pi * f * t + phi_rad)
    return round(x, 5)

#calling function 3
A = input("Enter the amplitude (A): ")
f = input("Enter the frequency (f): ")
phi = input("Enter the phase (phi in degrees): ")
t = input("Enter the time (t): ")
print("Pendulum position (x):", pendulum_position(float(A), float(f), float(phi), float(t)))