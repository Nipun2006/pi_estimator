# Monte Carlo Pi Estimation

A Python visualization of the Monte Carlo method to estimate the value of $\pi$. 

## How it Works
The simulation generates random coordinates $(x, y)$ within a square of area 4 ($2 \times 2$, ranging from -1 to 1). We then determine if each point falls inside the unit circle ($x^2 + y^2 \le 1$).

Since the ratio of the area of the circle to the square is $\frac{\pi}{4}$, we can estimate $\pi$ using:
$$\pi \approx 4 \times \frac{\text{points inside circle}}{\text{total points}}$$

## Results
With 100,000 trials, the simulation achieved an estimate of **3.14028**.

### Visualizations
1. **Circle Plot**: Shows the random distribution of points.
2. **Convergence Plot**: Shows the estimate stabilizing near $3.14159$ as trials increase.

## Requirements
- Python 3.x
- Matplotlib
- Numpy