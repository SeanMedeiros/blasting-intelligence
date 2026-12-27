; Inno Setup script — Windows installer of the desktop application.
; Built by desktop/build.py:  iscc /DAppVersion=x.y.z /DSourceDir=...\dist\BlastingIntelligence /DOutputDir=... windows.iss
; Per-user installation by default (no administrator rights needed); "Install for all users" is offered.

#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif

[Setup]
AppId={{6F1C8E2A-4B7D-4C55-9C1E-B1A57E1A0B10}
AppName=Blasting Intelligence
AppVersion={#AppVersion}
AppVerName=Blasting Intelligence {#AppVersion}
AppPublisher=Sean Carlos Medeiros Souza
AppPublisherURL=https://github.com/SeanMedeiros/blasting-intelligence
AppSupportURL=https://github.com/SeanMedeiros/blasting-intelligence/issues
DefaultDirName={autopf}\Blasting Intelligence
DefaultGroupName=Blasting Intelligence
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
LicenseFile={#SourceDir}\_internal\LICENSE
OutputDir={#OutputDir}
OutputBaseFilename=BlastingIntelligence-{#AppVersion}-windows-x64-setup
SetupIconFile={#SourceDir}\..\..\icons\icon.ico
UninstallDisplayIcon={app}\BlastingIntelligence.exe
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes

[Languages]
Name: "en"; MessagesFile: "compiler:Default.isl"
Name: "fr"; MessagesFile: "compiler:Languages\French.isl"
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Blasting Intelligence"; Filename: "{app}\BlastingIntelligence.exe"
Name: "{group}\Blasting Intelligence (demonstration)"; Filename: "{app}\BlastingIntelligence.exe"; Parameters: "--demo"
Name: "{autodesktop}\Blasting Intelligence"; Filename: "{app}\BlastingIntelligence.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\BlastingIntelligence.exe"; Description: "{cm:LaunchProgram,Blasting Intelligence}"; Flags: nowait postinstall skipifsilent

; The site database, backups and evidence files live in %LOCALAPPDATA%\Blasting Intelligence and are
; deliberately NOT removed by the uninstaller.
