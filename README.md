# LangExtract Demo

## Setup op nieuwe computer

### 1. Project kopiëren
**Optie A - Via USB/netwerkshare:**
- Kopieer hele `Langextract` map naar nieuwe computer

**Optie B - Via Git:**
```bash
git clone https://github.com/Pimmetjeoss/langextract_maintenance.git
cd langextract_maintenance
```

### 2. Python environment
```bash
# Virtual environment activeren
venv\Scripts\activate

# Dependencies installeren  
pip install langextract python-dotenv
```

### 3. API Key configureren
Maak `.env` bestand aan:
```
LANGEXTRACT_API_KEY=your_api_key_here
```

## Demo Presentatie

### Stap 1: Test Extract
```bash
python test_extract.py
```
- Open `test_visualisatie.html` in browser

### Stap 2: Maintenance Analysis  
```bash
python test_maintenance.py
```
- Open `maintenance_visualization.html` in browser

## Presentatie Flow

1. **Start** met test_extract.py (simpel voorbeeld)
2. **Toon** test_visualisatie.html in browser
3. **Run** test_maintenance.py (3 machines analyse)
4. **Toon** maintenance_visualization.html 
5. **Bespreek** praktische implementatie

## Belangrijke bestanden
- `venv/` - Python virtual environment (geactiveerd houden!)
- `.env` - API key configuratie  
- `*.py` - Demo scripts
- `*.html` - Visualisaties voor browser