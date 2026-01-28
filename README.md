# Certificate Generator

A Python script that generates personalized certificates by overlaying names onto a PDF template.

## Features

- Reads names from CSV file
- Overlays names onto PDF certificate template
- Uses custom font (Italianno-Regular.ttf) with fallback to Helvetica
- Outputs individual PDF certificates to `example_certs/` directory

## Setup

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

1. Add names to `example.csv` (one name per row under "Name" column)
2. Run the script:
   ```bash
   python generate_certs.py
   ```
3. Certificates will be generated in `example_certs/` directory

## Files

- `generate_certs.py` - Main certificate generation script
- `example_cert.pdf` - Certificate template
- `example.csv` - CSV file with names to generate certificates for
- `Italianno-Regular.ttf` - Custom font for certificate text
- `example_certs/` - Output directory (created automatically)