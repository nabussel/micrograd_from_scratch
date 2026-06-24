# micrograd-from-scratch

A small automatic differentiation engine and neural network library built from scratch in Python.

I built this to understand how backpropagation, gradients, neurons, layers, and simple multilayer perceptrons work under the hood. I wanted to believe backpropogation is just 
recursive chain rule for myself :)

## What this project does

This repo implements a tiny scalar-based autograd engine. Each value keeps track of the operation that created it, the previous values it depends on, and a gradient used during backpropagation.

The project includes:

- A `Value` class for scalar values
- Operator overloading for math expressions
- Automatic backpropagation through a computation graph
- Support for operations like addition, multiplication, power, division, negation, `tanh`    and `exp`
- A simple neural network module with neurons, layers, and an MLP
- Tests comparing the custom engine against PyTorch to make sure I'm not crazy

## Project structure

```text
.
├── engine.py          # Core Value class and autograd logic
├── neuralnetwork.py   # Neuron, Layer, and MLP classes
├── test.py            # Sanity checks against PyTorch
├── __init__.py
├── .gitignore
└── README.md
