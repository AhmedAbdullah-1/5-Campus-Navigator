# Campus Navigator

A simple Python project that finds the shortest route between university buildings using Dijkstra's algorithm.

## How it works
- Each building is a node.
- Each connection between two buildings is an edge.
- The distance between buildings is the edge weight.
- The user enters a starting place and a destination.
- The program displays the shortest route and its total distance.

## Requirements
- Python 3
- No extra libraries are needed.

## How to run
Open a terminal in this folder and run:

```bash
python main.py
```

## Available places
- Main Gate
- Computer Science Building
- Library
- Commerce Building
- Science Building
- Cafeteria
- Stadium

## Example
Starting place: Main Gate  
Destination: Stadium

Shortest route:
Main Gate -> Computer Science Building -> Commerce Building -> Stadium

Total distance: 420 meters

Note: The map and distances are sample data for this project. They can be changed in `create_map()`.
