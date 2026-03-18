# Amp BankDemo - Automated Recording Kit

## Quick Start

### 1. Clone the demo project
```powershell
git clone https://github.com/RocketSoftwareCOBOLandMainframe/BankDemo.git C:\Users\danie\BankDemo
```

### 2. Preview slides only (no Amp needed)
```powershell
# Open slides manually - use Arrow keys to navigate
start .\slides.html

# Or run script in dry-run mode (edit run_demo.ps1 and set $RunAmpCommands = $false)
.\run_demo.ps1
```

### 3. Record the full automated demo
```powershell
# 1. Open Camtasia and start a new recording
# 2. Run the automation script:
.\run_demo.ps1
# 3. Position: Browser (slides) on LEFT, Terminal on RIGHT
# 4. Press ENTER - the script handles everything else
# 5. Stop Camtasia when the script says "DEMO COMPLETE"
```

## What's in this kit

| File | Purpose |
|------|---------|
| `slides.html` | 19-slide HTML presentation (open in browser, fullscreen with F11) |
| `run_demo.ps1` | PowerShell automation: advances slides + runs Amp prompts in sequence |
| `README.md` | This file |

## Customization

Edit `run_demo.ps1` to adjust:
- `$SlideDisplayTime` — how long each explanation slide shows (default: 8s)
- `$PostPromptPause` — how long to pause after Amp finishes (default: 10s)
- `$SectionSlideTime` — how long section headers show (default: 6s)
- `$RunAmpCommands` — set to `$false` for slide-only preview
- `$BankDemoPath` — path to cloned BankDemo repo

## Recording Tips

- **Resolution:** Record at 1920x1080 for best quality
- **Layout:** Split screen — slides LEFT, terminal RIGHT
- **Browser:** Press F11 for fullscreen slides before starting
- **Terminal:** Use a dark theme with large font (16-18pt) for readability
- **Camtasia:** Add a 3-second intro and outro in post-production
- **Narration:** Record voiceover separately or use Camtasia's narration tool

## Slide Navigation (Manual)

If you want to present manually instead of automated:
- **Arrow Right / Space** — next slide
- **Arrow Left** — previous slide
- **Home** — first slide
- **End** — last slide
