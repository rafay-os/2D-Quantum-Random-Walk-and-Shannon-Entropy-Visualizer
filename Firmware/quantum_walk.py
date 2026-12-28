import serial
import math
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

PORT = 'COM12'
BAUD = 115200

ser = serial.Serial(PORT, BAUD, timeout=1)

x_pos = [0]
y_pos = [0]
all_bits = []

fig, ax = plt.subplots(figsize=(7, 7))
fig.suptitle('S31 Hardware 2D Quantum Random Walk Simulator')

def get_entropy(bits):
    if len(bits) < 10:
        return 0.0
    p1 = sum(bits) / len(bits)
    p0 = 1.0 - p1
    ent = 0.0
    if p0 > 0:
        ent -= p0 * math.log2(p0)
    if p1 > 0:
        ent -= p1 * math.log2(p1)
    return ent

def update(frame):
    while ser.in_waiting:
        line = ser.readline().decode('utf-8', errors='ignore').strip()
        parts = line.split(',')
        if len(parts) == 5:
            try:
                step = int(parts[0])
                x = int(parts[1])
                y = int(parts[2])
                b1 = int(parts[3])
                b2 = int(parts[4])

                x_pos.append(x)
                y_pos.append(y)
                all_bits.extend([b1, b2])
            except ValueError:
                pass

    if len(x_pos) > 1:
        ax.clear()
        ax.plot(x_pos, y_pos, color='#8e44ad', alpha=0.65, linewidth=1.3, label='Quantum Walk Path')
        ax.scatter(0, 0, color='green', s=90, zorder=5, label='Origin (0,0)')
        ax.scatter(x_pos[-1], y_pos[-1], color='red', s=90, zorder=6, label='Quantum Particle')

        ent = get_entropy(all_bits)
        dist = math.sqrt(x_pos[-1]**2 + y_pos[-1]**2)
        ax.set_title(f'Steps: {len(x_pos)-1} | Distance: {dist:.1f} | Shannon Entropy: {ent:.4f}')
        ax.set_xlabel('X Displacement (ESP32 Hardware Steps)')
        ax.set_ylabel('Y Displacement (ESP32 Hardware Steps)')
        ax.grid(True, linestyle='--', alpha=0.5)
        ax.legend(loc='upper right')

ani = FuncAnimation(fig, update, interval=150, cache_frame_data=False)
plt.tight_layout()
plt.show()
