"""Draw a house using tkinter."""
import tkinter as tk


def draw_house():
    """Create a window and draw a house."""
    # Create window
    root = tk.Tk()
    root.title("Maja")
    root.geometry("800x600")
    root.configure(bg="white")
    
    # Create canvas
    canvas = tk.Canvas(root, width=800, height=600, bg="white")
    canvas.pack()
    
    # Draw house base (rectangle)
    canvas.create_rectangle(200, 300, 600, 500, fill="lightblue", outline="black", width=2)
    
    # Draw roof (triangle)
    canvas.create_polygon(150, 300, 400, 150, 650, 300, fill="brown", outline="black", width=2)
    
    # Draw door (rectangle)
    canvas.create_rectangle(350, 400, 450, 500, fill="darkgreen", outline="black", width=2)
    
    # Draw door handle (small circle)
    canvas.create_oval(430, 450, 440, 460, fill="gold", outline="black", width=1)
    
    # Draw left window
    canvas.create_rectangle(250, 350, 320, 420, fill="yellow", outline="black", width=2)
    canvas.create_line(285, 350, 285, 420, fill="black", width=1)  # Vertical line
    canvas.create_line(250, 385, 320, 385, fill="black", width=1)  # Horizontal line
    
    # Draw right window
    canvas.create_rectangle(480, 350, 550, 420, fill="yellow", outline="black", width=2)
    canvas.create_line(515, 350, 515, 420, fill="black", width=1)  # Vertical line
    canvas.create_line(480, 385, 550, 385, fill="black", width=1)  # Horizontal line
    
    # Draw chimney
    canvas.create_rectangle(550, 150, 600, 250, fill="red", outline="black", width=2)
    
    # Draw sun (circle)
    canvas.create_oval(50, 50, 150, 150, fill="yellow", outline="orange", width=2)
    
    # Draw grass (rectangle at bottom)
    canvas.create_rectangle(0, 500, 800, 600, fill="green", outline="green")
    
    root.mainloop()


if __name__ == "__main__":
    draw_house()
