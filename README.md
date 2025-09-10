# 🚀 SmartPDFRenamer

SmartPDFRenamer is a Python tool that automatically renames PDF files based on extracted user and registration information using OCR.

---

## ✨ Features

✅ Processes all PDFs in the `entrada` folder
✅ Extracts user name (**Usuário**) and registration ID (**Registro**) from each PDF using OCR
✅ Renames and copies PDFs to the `renomeados` folder in the format: `Nome Registro` (e.g., `Ana clara de Castro B502257.pdf`)
✅ Uses a dedicated `temp` folder for image processing
✅ Handles errors and invalid filenames automatically

---

## 🛠️ Requirements

- Python 3.7 or higher
- Dependencies listed in `requirements.txt`  
	_Install with:_  
	```bash
	pip install -r requirements.txt
	```
- Internet connection (for OCR API)

---

## 📦 Usage

1. Place your PDF files in the `entrada` folder.
2. Run the script:
	 ```bash
	 python main.py
	 ```
3. Renamed PDFs will appear in the `renomeados` folder.

---

## ⚙️ Configuration

- The OCR API key is set in `main.py` (`OCR_API_KEY`)
- Temporary images are stored in the `temp` folder

---

## 🧩 How it works

1. The script scans the `entrada` folder for PDF files.
2. Each PDF is converted to images and sent to the OCR API.
3. The script extracts the user's name and registration ID from the OCR text.
4. The PDF is copied to the `renomeados` folder with the new name.

---

## 🆘 Troubleshooting

- If you see SSL warnings, they are expected due to disabled certificate verification for the OCR API.
- If a PDF cannot be renamed, check that it contains the required fields: `Usuário` and `Registro`.

---

## 📄 License

MIT