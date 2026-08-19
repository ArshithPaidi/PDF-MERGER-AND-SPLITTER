# 📄 PDF Merger & Splitter

**A fast, lightweight Python utility to merge multiple PDF files or split documents into specific page ranges locally.**

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Library](https://img.shields.io/badge/Library-PyPDF2%20%2F%20pypdf-FFD43B?style=for-the-badge&logo=python&logoColor=black)](https://pypi.org/project/pypdf/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

---

## 📌 Metadata & Overview

This repository contains the codebase for the **PDF Merger & Splitter** project completed as part of a 4-week internship program.

| Parameter | Details |
| :--- | :--- |
| **Intern Name** | Arshith Paidi |
| **Intern ID** | `CITS8573` |
| **Duration** | 4 Weeks |
| **Language** | Python 3.8+ |

---

## ✨ Features

* **Merge Mode:** Combine multiple PDF documents into a single output file while retaining original order.
* **Split Mode:** Extract single pages or custom page ranges (e.g., pages 1–4, 7, 10–12) into standalone PDF files.
* **Privacy Focused:** Process all documents locally on your device without uploading files to external servers.

---

## 📂 Directory Structure

```text
.
├── src/
│   ├── merger.py       # Logic for merging PDFs
│   ├── splitter.py     # Logic for page extraction & splitting
│   └── main.py         # Application entry point
├── sample_pdfs/        # Input directory for sample files
├── requirements.txt    # Project dependencies
└── README.md           # Documentation
```

---

## 🚀 Quick Start

### 1. Prerequisites
Ensure you have Python 3.8 or higher installed on your system.
```bash
python --version
```

### 2. Installation
Clone the repository and install required dependencies:
```bash
git clone https://github.com/your-username/pdf-merger-splitter.git
cd pdf-merger-splitter
pip install -r requirements.txt
```

### 3. Execution
Run the application main script:
```bash
python src/main.py
```

---

## 🛠️ Tech Stack

* **Language:** Python
* **PDF Processing:** `pypdf` / `PyPDF2`
* **Interface:** Command-Line Interface (CLI) / `tkinter` (GUI)

---

## 📄 License

This project is licensed under the MIT License - see the `LICENSE` file for details.
