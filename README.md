# 🍽️ Restaurant Billing System

A lightweight, terminal-based **Python** application designed to streamline the ordering process and generate itemized billing receipts for restaurants. This project focuses on modularity and user-friendly interaction.

---

## 🚀 Features

* **Dynamic Menu Display**: Lists food items and prices clearly from a dedicated module.
* **Case-Insensitive Input**: Handles user orders regardless of capitalization (e.g., 'Pizza' or 'pizza').
* **Automated Calculations**: Instantly computes item totals and the final grand total.
* **Modular Architecture**: Separates concerns between data management, billing logic, and application flow.

---

## 📂 Project Structure

The repository is organized to ensure code maintainability:

| File | Description |
| :--- | :--- |
| `main.py` | The driver script. Handles the user input loop and system orchestration. |
| `menu.py` | Contains the dictionary of food items and the `display_menu()` function. |
| `billing.py` | Contains the logic for processing the order list and generating the receipt. |

---

## 🛠️ Installation & Usage

### Prerequisites
* Python 3.x installed on your system.

### Setup
1. **Clone the Repository**:
   ```bash
   git clone [https://github.com/niranjanparmar/Restaurant-Billing.git](https://github.com/niranjanparmar/Restaurant-Billing.git)
   cd Restaurant-Billing
