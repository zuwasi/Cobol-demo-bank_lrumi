###############################################################################
#  Amp BankDemo - Automated Recording Script
###############################################################################

# =================== CONFIGURATION ===================

$BankDemoPath = "C:\Users\danie\BankDemo"
$SlidesPath   = "C:\Users\danie\Documents\AmpBankDemo\slides.html"
$SlideDisplayTime = 8
$PostPromptPause  = 10
$SectionSlideTime = 6
$RunAmpCommands = $true
$AmpExe = "amp"

# =================== PROMPT DEFINITIONS ===================

$DemoSteps = @(
    @{ Slide = 0;  Type = "slide";  Pause = $SectionSlideTime; Desc = "Title slide" }
    @{ Slide = 1;  Type = "slide";  Pause = $SlideDisplayTime; Desc = "The Challenge" }
    @{ Slide = 2;  Type = "slide";  Pause = $SlideDisplayTime; Desc = "What is Amp" }

    @{ Slide = 3;  Type = "slide";  Pause = $SectionSlideTime; Desc = "Section 1 header" }
    @{ Slide = 4;  Type = "prompt"; Pause = $PostPromptPause;  Desc = "Architecture walkthrough"
       Prompt = "Walk me through the architecture of this BankDemo COBOL application. Show me how a customer logs in, views their accounts, and transfers funds. Generate a mermaid diagram of the program call flow." }
    @{ Slide = 5;  Type = "prompt"; Pause = $PostPromptPause;  Desc = "Data structure translation"
       Prompt = "Explain the CBANKDAT.cpy copybook in sources/copybook/ - what does the 6,144-byte BANK-EVERYTHING structure contain? Make it understandable for a Java developer. Describe each major section." }
    @{ Slide = 6;  Type = "prompt"; Pause = $PostPromptPause;  Desc = "Call chain mapping"
       Prompt = "Create a mermaid diagram showing all program call chains in sources/cobol/core/ - which programs EXEC CICS LINK to which other programs. Trace every LINK statement." }

    @{ Slide = 7;  Type = "slide";  Pause = $SectionSlideTime; Desc = "Section 2 header" }
    @{ Slide = 8;  Type = "prompt"; Pause = $PostPromptPause;  Desc = "Bug detection"
       Prompt = "Review sources/cobol/core/SBANK00P.cbl for bugs, typos, code quality issues, and potential problems. Be thorough - this is a production banking system. List every finding with line numbers." }
    @{ Slide = 9;  Type = "prompt"; Pause = $PostPromptPause;  Desc = "Hidden business rules"
       Prompt = "Find any hidden or unusual business rules buried in the copybooks in sources/copybook/. Look for 88-level conditions, REDEFINES, and hardcoded values that might surprise a new developer." }
    @{ Slide = 10; Type = "prompt"; Pause = $PostPromptPause;  Desc = "Security audit"
       Prompt = "Do a security audit of the authentication flow. Check sources/cobol/core/SBANK10P.cbl, sources/cobol/core/BBANK10P.cbl, and sources/copybook/CBANKDAT.cpy for vulnerabilities like clear-text credentials, missing lockout, input validation gaps." }

    @{ Slide = 11; Type = "slide";  Pause = $SectionSlideTime; Desc = "Section 3 header" }
    @{ Slide = 12; Type = "prompt"; Pause = $PostPromptPause;  Desc = "REST API generation"
       Prompt = "Generate a REST API specification in OpenAPI/Swagger YAML format that wraps the BBANK30P account listing business logic in sources/cobol/core/BBANK30P.cbl. Map the COBOL COMMAREA fields from CBANKDAT.cpy to JSON request/response objects." }
    @{ Slide = 13; Type = "prompt"; Pause = $PostPromptPause;  Desc = "VSAM to SQL conversion"
       Prompt = "Compare the VSAM version at sources/cobol/data/vsam/DBANK03P.cbl with the SQL version at sources/cobol/data/sql/DBANK03P.cbl. Explain the differences and what it takes to convert VSAM data access to SQL." }

    @{ Slide = 14; Type = "slide";  Pause = $SectionSlideTime; Desc = "Section 4 header" }
    @{ Slide = 15; Type = "prompt"; Pause = $PostPromptPause;  Desc = "Documentation generation"
       Prompt = "Generate a developer onboarding guide for this BankDemo application. Include: architecture overview, how the three-tier pattern works (Screen/Business/Data), the COMMAREA data flow, key copybooks to know, and the screen navigation flow from login to fund transfer." }

    @{ Slide = 16; Type = "slide";  Pause = $SlideDisplayTime; Desc = "ROI slide" }
    @{ Slide = 17; Type = "slide";  Pause = $SlideDisplayTime; Desc = "Enterprise features" }
    @{ Slide = 18; Type = "slide";  Pause = $SectionSlideTime; Desc = "Closing slide" }
)

# =================== HELPER FUNCTIONS ===================

Add-Type @"
using System;
using System.Runtime.InteropServices;
public class Win32 {
    [DllImport("user32.dll")]
    public static extern bool SetForegroundWindow(IntPtr hWnd);
}
"@

function Send-SlideAdvance {
    # Find the browser window and send Right Arrow
    $browser = Get-Process -Name msedge, chrome, firefox -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($browser -and $browser.MainWindowHandle -ne [IntPtr]::Zero) {
        [Win32]::SetForegroundWindow($browser.MainWindowHandle) | Out-Null
        Start-Sleep -Milliseconds 300
        Add-Type -AssemblyName System.Windows.Forms
        [System.Windows.Forms.SendKeys]::SendWait("{RIGHT}")
        Start-Sleep -Milliseconds 300
    }
    # Bring terminal back to foreground
    $terminal = Get-Process -Id $PID
    if ($terminal.MainWindowHandle -ne [IntPtr]::Zero) {
        [Win32]::SetForegroundWindow($terminal.MainWindowHandle) | Out-Null
    }
}

function Write-DemoHeader {
    param([string]$Text, [string]$Color = "Cyan")
    Write-Host ""
    Write-Host ("=" * 70) -ForegroundColor DarkGray
    Write-Host "  $Text" -ForegroundColor $Color
    Write-Host ("=" * 70) -ForegroundColor DarkGray
    Write-Host ""
}

function Run-AmpPrompt {
    param([string]$Prompt, [string]$WorkDir)

    Write-Host "  Prompt: " -ForegroundColor DarkGray -NoNewline
    Write-Host $Prompt -ForegroundColor Yellow
    Write-Host ""

    if ($RunAmpCommands) {
        & $AmpExe -x $Prompt 2>&1 | ForEach-Object {
            Write-Host $_ -ForegroundColor White
        }
    } else {
        Write-Host "  [DRY RUN - amp command skipped]" -ForegroundColor DarkYellow
        Start-Sleep -Seconds 3
    }
}

function Show-Countdown {
    param([int]$Seconds, [string]$Label = "Next step in")
    for ($i = $Seconds; $i -gt 0; $i--) {
        Write-Host ("`r  $Label ${i}s...  ") -ForegroundColor DarkGray -NoNewline
        Start-Sleep -Seconds 1
    }
    Write-Host "`r                              `r" -NoNewline
}

# =================== PRE-FLIGHT CHECKS ===================

Write-DemoHeader "Amp BankDemo - Automated Demo Recording" "Cyan"

if (-not (Test-Path $BankDemoPath)) {
    Write-Host "  BankDemo repo not found at: $BankDemoPath" -ForegroundColor Red
    Write-Host "  Run: git clone https://github.com/RocketSoftwareCOBOLandMainframe/BankDemo.git $BankDemoPath" -ForegroundColor Yellow
    exit 1
}

if (-not (Test-Path $SlidesPath)) {
    Write-Host "  Slides not found at: $SlidesPath" -ForegroundColor Red
    exit 1
}

if ($RunAmpCommands) {
    $ampCheck = Get-Command $AmpExe -ErrorAction SilentlyContinue
    if (-not $ampCheck) {
        Write-Host "  Amp CLI not found. Install from https://ampcode.com/install" -ForegroundColor Red
        exit 1
    }
}

# =================== READY TO GO ===================

Write-Host "  Configuration:" -ForegroundColor White
Write-Host "    BankDemo path:      $BankDemoPath" -ForegroundColor Gray
Write-Host "    Slides path:        $SlidesPath" -ForegroundColor Gray
Write-Host "    Run Amp commands:   $RunAmpCommands" -ForegroundColor Gray
Write-Host "    Slide display time: ${SlideDisplayTime}s" -ForegroundColor Gray
Write-Host "    Post-prompt pause:  ${PostPromptPause}s" -ForegroundColor Gray
Write-Host ""
Write-Host "  INSTRUCTIONS:" -ForegroundColor Green
Write-Host "    1. Start Camtasia / OBS recording NOW" -ForegroundColor White
Write-Host "    2. Position browser (slides) on LEFT half of screen" -ForegroundColor White
Write-Host "    3. Position this terminal on RIGHT half of screen" -ForegroundColor White
Write-Host "    4. Press ENTER to begin the automated demo" -ForegroundColor White
Write-Host ""

Write-DemoHeader "Opening slides in browser..." "Green"
$slideFileUrl = "file:///" + ($SlidesPath -replace "\\","/") + "#slide-0"
Start-Process $slideFileUrl
Start-Sleep -Seconds 4
Add-Type -AssemblyName System.Windows.Forms

Read-Host "  Press ENTER when ready to start recording"

# =================== MAIN DEMO LOOP ===================

Write-DemoHeader "DEMO STARTED" "Green"
$startTime = Get-Date

$isFirstSlide = $true
foreach ($step in $DemoSteps) {
    $slideNum = $step.Slide
    $stepType = $step.Type
    $stepDesc = $step.Desc
    $pause    = $step.Pause

    Write-DemoHeader "Slide $slideNum - $stepDesc" "Cyan"

    if ($isFirstSlide) {
        $isFirstSlide = $false
        # Slide 0 is already showing from browser open
    } else {
        Send-SlideAdvance
    }

    if ($stepType -eq "slide") {
        Write-Host "  [Showing slide for ${pause}s]" -ForegroundColor DarkGray
        Show-Countdown -Seconds $pause -Label "Advancing in"
    }
    elseif ($stepType -eq "prompt") {
        Write-Host "  [Showing prompt slide for 3s before running...]" -ForegroundColor DarkGray
        Start-Sleep -Seconds 3

        Write-DemoHeader "Running Amp..." "Yellow"
        Run-AmpPrompt -Prompt $step.Prompt -WorkDir $BankDemoPath

        Write-Host ""
        Write-Host "  [Amp finished - pausing ${pause}s for review]" -ForegroundColor Green
        Show-Countdown -Seconds $pause -Label "Next step in"
    }
}

# =================== DONE ===================

$elapsed = (Get-Date) - $startTime
Write-DemoHeader "DEMO COMPLETE" "Green"
$duration = $elapsed.Minutes.ToString() + "m " + $elapsed.Seconds.ToString() + "s"
Write-Host "  Total duration: $duration" -ForegroundColor White
Write-Host "  Stop your Camtasia / OBS recording now!" -ForegroundColor Yellow
Write-Host ""
