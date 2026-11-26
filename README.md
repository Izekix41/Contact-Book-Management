# Contact-Book-Management
A lightweight, command-line Contact Book application written in Python. It utilizes object-oriented programming principles and local JSON file storage to allow users to efficiently add, update, remove, and persist contact details with built-in input validation."

# Contact Book Management System

A lightweight, console-based Contact Book manager built in Python. This application uses Object-Oriented Programming (OOP) and JSON file handling to allow users to create, load, update, and persist contact lists cleanly.

## Features
* **File Management:** Create new contact files or load existing `.json` contact lists.
* **CRUD Operations:** Add new contacts, remove existing ones, or replace/update contact details.
* **Data Persistence:** Automatically saves contact entries locally using Python's built-in `json` module.
* **Input Validation:** Handles missing files gracefully (`FileNotFoundError`) and sanitizes user inputs (`.strip().lower()`) to prevent duplicate entries.

## Tech Stack
* **Language:** Python 3
* **Built-in Modules:** `json`, `os`

## How to Run
1. Clone or download the repository to your local machine (or mobile IDE like Pydroid 3).
2. Run the script using Python:
   ```bash
   python main.py
   
