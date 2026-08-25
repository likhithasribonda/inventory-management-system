# Inventory Management System

A menu-driven Inventory Management System developed using Python and MySQL.

## 📌 Project Overview

This project is designed to manage products, suppliers, purchases, and sales through a Python-based application connected to a MySQL database.

The system automatically updates product stock when purchases and sales are recorded.

## 🚀 Features

- View Products
- Add Product
- Update Product
- Delete Product
- Add Purchase
- Record Sale
- View Suppliers
- Automatic stock updates
- Stock availability validation
- MySQL database integration
- Input validation and error handling

## 🛠️ Technologies Used

- Python
- MySQL
- MySQL Connector/Python
- python-dotenv

## 🗄️ Database Tables

The project uses the following tables:

- `products`
- `suppliers`
- `purchases`
- `sales`
- `users`

## 📂 Project Structure

```text
inventory-management-system/
│
├── main.py
├── db.py
├── inventory.sql
├── requirements.txt
├── .gitignore
├── README.md
└── .env