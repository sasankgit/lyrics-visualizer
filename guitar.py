import time
import random
import math
import sys
import threading

# Adjustable timing (seconds per line)
TYPING_DURATION = 3.0

class Visualizer:
    def __init__(self):
        self.running = True
        self.heights = [random.uniform(2, 5) for _ in range(60)]
    
    def draw_bars(self, heights):
        bars = ["▁", "▂", "▃", "▄", "▅", "▆", "▇", "█"]
        line = ""
        for h in heights:
            idx = min(int(h), len(bars) - 1)
            line += bars[idx]
        return line
    
    def generate_smooth_heights(self, prev_heights):
        new_heights = []
        for i in range(len(prev_heights)):
            wave = math.sin(time.time() * 3 + i * 0.5) * 2
            target = prev_heights[i] + random.uniform(-1.5, 1.5) + wave
            new_height = prev_heights[i] * 0.7 + target * 0.3
            new_height = max(0, min(7, new_height))
            new_heights.append(new_height)
        return new_heights
    
    def animate(self):
        while self.running:
            self.heights = self.generate_smooth_heights(self.heights)
            bars = self.draw_bars(self.heights)
            sys.stdout.write(f"\r\033[96m{bars}\033[0m")
            sys.stdout.flush()
            time.sleep(0.03)
    
    def stop(self):
        self.running = False

def type_text(text, duration):
    delay = duration / len(text)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def main():
    lines = [
        "Yahin Marna Aur Jeena",
        "Yahin Mandir Aur Madeena.."
    ]
    
    print("\033[?25l", end="")  # Hide cursor
    
    try:
        # Start visualizer in background
        viz = Visualizer()
        viz_thread = threading.Thread(target=viz.animate, daemon=True)
        viz_thread.start()
        
        # Wait a bit for visualizer to start
        time.sleep(2)
        
        # Stop visualizer and move to next line
        viz.stop()
        time.sleep(0.1)
        print()
        
        # Type each line
        for line in lines:
            type_text(line, TYPING_DURATION)
            time.sleep(0.5)
        
        print("\033[?25h", end="")  # Show cursor
        
    except KeyboardInterrupt:
        viz.stop()
        print("\n\033[?25h")
        sys.exit(0)

if __name__ == "__main__":
    main()