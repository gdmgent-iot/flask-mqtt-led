# Flask LED Control - Raspberry Pi 5

Een Flask web applicatie voor het besturen van een LED via GPIO op een Raspberry Pi 5 met behulp van de gpiozero bibliotheek.

## Hardware Vereisten

- **Raspberry Pi 5** met Raspberry Pi OS
- **LED** (standaard rood, 3mm of 5mm)
- **Weerstand** (220Ω aanbevolen voor 3.3V)
- **Breadboard** en jumper draden
- **Internet verbinding** voor package installatie

## Features

- **Web interface** voor LED besturing
- **Real-time controle** via AJAX requests
- **GPIO 17** configuratie met gpiozero
- **Responsive design** voor mobiele apparaten
- **Status feedback** - zie direct of LED aan/uit staat
- **Modulaire architectuur** met Flask blueprints

## Hardware Setup

### Breadboard Verbindingen

```
Raspberry Pi 5          LED Circuit
GPIO 17 (Pin 11) -----> Weerstand (220Ω) -----> LED (+)
GND (Pin 6)      -----> LED (-)
```

### Pin Layout Referentie
```
Raspberry Pi 5 GPIO Header:
     3.3V  [ 1] [ 2]  5V
   GPIO 2  [ 3] [ 4]  5V
   GPIO 3  [ 5] [ 6]  GND      <-- Gebruik deze GND
   GPIO 4  [ 7] [ 8]  GPIO 14
      GND  [ 9] [10]  GPIO 15
  GPIO 17  [11] [12]  GPIO 18  <-- GPIO 17 (Pin 11)
  GPIO 27  [13] [14]  GND
  GPIO 22  [15] [16]  GPIO 23
     3.3V  [17] [18]  GPIO 24
  GPIO 10  [19] [20]  GND
   GPIO 9  [21] [22]  GPIO 25
  GPIO 11  [23] [24]  GPIO 8
      GND  [25] [26]  GPIO 7
```

Belangrijk: Gebruik altijd een weerstand om de LED te beschermen!

## Software Installatie

### 1. Raspberry Pi OS Voorbereiding

```bash
# Update systeem packages
sudo apt update && sudo apt upgrade -y

# GPIO permissies (voor gpiozero)
sudo usermod -a -G gpio $USER
```

Log uit en opnieuw in na het toevoegen aan de gpio groep!

### 2. Project Setup

```bash
# Clone of download project
git clone <repository-url>
cd flask_demo_modulair_env

# Of download en unzip het project
# Dan navigeer naar de project directory
```

### 3. Python Virtual Environment

```bash
# Maak virtual environment aan
python3 -m venv venv

# Activeer virtual environment
source venv/bin/activate

# Installeer dependencies
pip install -r requirements.txt
```

### 4. Configuratie

```bash
# Controleer .env bestand (al aanwezig)
cat .env
```

Default configuratie:
```env
FLASK_ENV=development
SECRET_KEY=change-me
DEBUG=True
HOST=0.0.0.0
PORT=5000
```

## Applicatie Starten

### Development Mode

```bash
# Zorg dat virtual environment actief is
source venv/bin/activate

# Start de applicatie
python wsgi.py
```

De applicatie is nu beschikbaar op:
- **Lokaal**: http://localhost:5000
- **Netwerk**: http://[PI_IP_ADDRESS]:5000

### Production Mode (optioneel)

```bash
# Installeer gunicorn
pip install gunicorn

# Start met gunicorn
gunicorn --bind 0.0.0.0:5000 --workers 2 wsgi:app
```

## Gebruikersinterface

Open een webbrowser en ga naar je Raspberry Pi IP adres:

```
http://192.168.1.100:5000  (vervang door jouw Pi IP)
```

### Interface Features:
- **Status indicator**: Toont huidige LED staat (aan/uit)
- **Aan knop**: Zet LED aan via GPIO 17
- **Uit knop**: Zet LED uit via GPIO 17
- **Real-time updates**: Status wordt direct bijgewerkt

## Project Structuur

```
flask_demo_modulair_env/
├── app/                    # Flask applicatie package
│   ├── __init__.py        # Application factory
│   ├── routes/            # HTTP route handlers
│   │   ├── __init__.py
│   │   └── main.py        # Hoofdroutes (/, /led)
│   └── services/          # Hardware services
│       ├── __init__.py
│       └── led.py         # LED GPIO control met gpiozero
├── templates/             # Jinja2 HTML templates
│   └── index.html        # Hoofdpagina met LED controls
├── static/               # Statische bestanden
│   └── app.css          # Styling
├── venv/                # Python virtual environment
├── requirements.txt     # Python dependencies
├── wsgi.py             # WSGI entry point
├── .env               # Environment configuratie
└── README.md         # Deze documentatie
```

## API Endpoints

### Web Interface
- `GET /` - Hoofdpagina met LED besturing

### API Endpoints
- `POST /led` - LED aan/uit schakelaar

#### POST /led Request Format:
```json
{
  "action": "on"    // of "off"
}
```

#### Response Format:
```json
{
  "state": "on"     // of "off"
}
```

## Development

### Lokale Development (zonder hardware)

Voor development zonder Raspberry Pi hardware:

```bash
# Installeer mock GPIO voor development
pip install fake-rpi

# Export environment variable
export GPIOZERO_PIN_FACTORY=mock
```

### Code Aanpassingen

**LED GPIO Pin wijzigen** (in `app/services/led.py`):
```python
# Verander GPIO pin nummer
led = LED(18)  # Was 17, nu GPIO 18
```

**Debug Mode uitschakelen** (in `.env`):
```env
DEBUG=False
FLASK_ENV=production
```

## Troubleshooting

### Veelvoorkomende Problemen

**1. Permission Denied - GPIO**
```bash
# Controleer gpio groep membership
groups $USER

# Voeg user toe aan gpio groep
sudo usermod -a -G gpio $USER

# Log uit en weer in
```

**2. LED werkt niet**
- Controleer breadboard verbindingen
- Controleer weerstand waarde (220Ω)
- Test met multimeter
- Controleer LED polariteit (+/-)

**3. Web interface niet bereikbaar**
```bash
# Controleer of applicatie draait
ps aux | grep python

# Controleer netwerk verbinding
ip addr show

# Controleer firewall (indien actief)
sudo ufw status
```

**4. Import errors**
```bash
# Herinstalleer dependencies
pip install --force-reinstall -r requirements.txt

# Controleer virtual environment
which python
```

### Debug Commands

```bash
# Test GPIO direct
python3 -c "from gpiozero import LED; led = LED(17); led.on(); input('LED aan - druk Enter'); led.off()"

# Controleer Flask logs
python wsgi.py  # Kijk naar console output

# Test netwerkverbinding
curl http://localhost:5000/
```

## Dependencies

Zie `requirements.txt`:
- **Flask** - Web framework
- **gpiozero** - Raspberry Pi GPIO library
- **python-dotenv** - Environment variable management

## Beveiliging

Voor productiegebruik:
- Verander `SECRET_KEY` in `.env`
- Configureer firewall regels
- Gebruik HTTPS (reverse proxy met nginx)
- Beperk netwerk toegang indien nodig

## Mobiele Toegang

De interface is responsive en werkt op smartphones:
- Open webbrowser op telefoon
- Ga naar `http://[PI_IP]:5000`
- Voeg toe aan homescreen voor snelle toegang

## Uitbreidingsmogelijkheden

- **Meerdere LED's**: Voeg meer GPIO pins toe
- **PWM dimming**: Gebruik `PWMLED` in plaats van `LED`
- **Sensoren**: Voeg temperature/humidity sensoren toe
- **WebSocket**: Real-time bidirectionele communicatie
- **Database**: Log LED status changes
- **Timer functies**: Automatisch aan/uit schakelen

## Licentie

Vrij te gebruiken voor educatieve doeleinden.

## Auteurs

Frederick Roegiers